# Internal implementation for the Single and Batch parameter sets.
function Invoke-PersonaQuestions {
 param([string]$Bot,[string]$Prompt,[string]$SourceCsv,[switch]$Conversation,[string]$ResultsCsv)
 $ErrorActionPreference='Stop'
 $batch=![string]::IsNullOrEmpty($SourceCsv)
 if ($batch) {
  $jobs=@(Import-Csv -LiteralPath $SourceCsv -Encoding UTF8)
  if (!$jobs.Count -or 'bot' -notin $jobs[0].PSObject.Properties.Name -or 'prompt' -notin $jobs[0].PSObject.Properties.Name) {throw 'Expected a UTF-8 CSV with bot,prompt headers and at least one data row.'}
 } else {$jobs=@([pscustomobject]@{bot=$Bot;prompt=$Prompt})}
 # Validate the entire input before making the first billable call.
 $n=0
 foreach ($job in $jobs) {
  $n++; if ($job.bot -notmatch '^[A-Za-z0-9][A-Za-z0-9_-]*$' -or [string]::IsNullOrWhiteSpace($job.prompt)) {throw "Invalid bot name or empty prompt in data row $n."}
 }
 $exe=(Get-Command hermes -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
 if ($ResultsCsv) {
  $ResultsCsv=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($ResultsCsv)
  # Atomic no-clobber, including the input CSV itself. Fail before model use.
  [IO.File]::Open($ResultsCsv,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None).Dispose()
 }
 $utf8=New-Object System.Text.UTF8Encoding($false)
 $tmpRoot=if($env:TMPDIR){$env:TMPDIR}else{[IO.Path]::GetTempPath()}
 $work=Join-Path $tmpRoot ('persona-questions-'+[guid]::NewGuid().ToString('N')); $null=New-Item -ItemType Directory -Path $work
 $q=Join-Path $work 'question.txt'; $errFile=Join-Path $work 'stderr.txt'
 $sessions=@{}; $blocked=@{}; $n=0; $failures=0; $oldEncoding=[Console]::OutputEncoding
 try {
  [Console]::OutputEncoding=$utf8
  foreach ($job in $jobs) {
   $n++; $name=[string]$job.bot; $text=[string]$job.prompt
   $r=[pscustomobject][ordered]@{row=$n;bot=$name;prompt=$text;answer='';status='OK';session='';error=''}
   if ($Conversation -and $blocked.ContainsKey($name)) {$r.status='Skipped'; $r.error='An earlier turn in this bot conversation failed.'}
   else {
    try {
     [IO.File]::WriteAllText($q,$text,$utf8)
     $argv=@('--profile',$name,'chat','--query-file',$q,'--format','stream-json')
     if ($Conversation -and $sessions.ContainsKey($name)) {$argv+=@('--resume',$sessions[$name])}
     $previous=$ErrorActionPreference
     try {$ErrorActionPreference='Continue'; $lines=@(& $exe @argv 2> $errFile); $code=$LASTEXITCODE} finally {$ErrorActionPreference=$previous}
     $end=@(foreach($line in $lines){if($line.Trim()){ $event=$line | ConvertFrom-Json; if($event.type -eq 'result'){$event} }})
     if($code -ne 0 -or $end.Count -ne 1 -or $null -eq $end[0].exit_code -or $end[0].exit_code -ne 0 -or [string]::IsNullOrWhiteSpace($end[0].text)) {
      $detail=if($end.Count -and $end[-1].error){$end[-1].error}else{(Get-Content -LiteralPath $errFile -Tail 3 -ErrorAction SilentlyContinue) -join ' '}; throw "Hermes failed or returned no successful answer (exit $code). $detail"
     }
     $r.answer=$end[0].text; $r.session=$end[0].session_id
     if($Conversation){if([string]::IsNullOrWhiteSpace($r.session)){throw 'No session ID returned; cannot safely continue this conversation.'}; $sessions[$name]=$r.session}
    } catch {$r.status='Error'; $r.error=$_.Exception.Message; if($Conversation){$blocked[$name]=$true}}
   }
   if($r.status -ne 'OK'){$failures++}
   if($ResultsCsv){$r | Export-Csv -LiteralPath $ResultsCsv -Append -NoTypeInformation -Encoding UTF8}
   elseif($batch){Write-Output $r}
   elseif($r.status -eq 'OK'){Write-Output $r.answer}
   if(!$ResultsCsv -and $r.status -ne 'OK'){Write-Warning "Row $n ($name): $($r.error)"}
  }
 } finally {[Console]::OutputEncoding=$oldEncoding; Remove-Item -LiteralPath $work -Recurse -Force}
 if($ResultsCsv){Write-Host "Saved $n row(s) to $ResultsCsv"}
 if($failures){throw "$failures of $n row(s) failed or were skipped."}
}
