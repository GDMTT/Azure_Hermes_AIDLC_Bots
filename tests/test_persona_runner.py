"""Offline tests: explicit CLI event fixtures, never live Bot output."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PS = shutil.which('pwsh') or shutil.which('powershell')


@unittest.skipUnless(PS, 'PowerShell unavailable')
class PersonaRunnerTests(unittest.TestCase):
    @unittest.skipUnless(os.name == 'nt', 'Windows CLI fixture')
    def test_live_adapter_with_local_fake_cli_and_replay(self):
        # Exercises argument passing, context carry, collection and replay without a provider.
        with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as tmp:
            base = Path(tmp)
            stub = base / 'hermes.cmd'
            stub.write_text('@echo off\necho Session: fixture 1>&2\nif defined FIXTURE_LOOKUP if "%~n5"=="architect-design.prompt" echo {"type":"tool_use","name":"web_search"}\n' + 'for %%a in (%*) do if "%%~a"=="--run-budget" (echo Unsupported gateway CLI options: --run-budget 1>&2 & exit /b 2)\n' + 'echo {"type":"system","model":"offline-fixture"}\n' + 'echo {"type":"result","text":"Fixture response only.","exit_code":0,"session_id":"fixture"}\n')
            env = dict(os.environ, PATH=tmp + os.pathsep + str(Path(os.environ['SystemRoot']) / 'System32'))
            script = str(ROOT / 'scripts/Test-HermesPersonas.ps1')
            prefix = [shutil.which('powershell') or PS, '-NoProfile', '-File', script]
            out = base / 'out'
            subprocess.run(prefix + ['-Live', '-ConfirmIsolatedProfiles','-OutputRoot',str(out)], env=env, check=True, capture_output=True)
            run = next(out.iterdir())
            rows = json.loads((run/'results.json').read_text(encoding='utf-8-sig'))
            self.assertEqual(len(rows), 4)
            for profile in ('azure-platform-architect', 'architecture-reviewer'):
                report = json.loads((run/'bots'/profile/'results.json').read_text(encoding='utf-8-sig'))
                self.assertEqual([r['case'] for r in report], ['design', 'boundary'])
                self.assertTrue(all(r['profile'] == profile and 'candidate' not in r for r in report))
                self.assertIn('## ' + profile, (run/'review.md').read_text(encoding='utf-8-sig'))
            self.assertTrue(all(r['model']=='offline-fixture' and r['status']=='NeedsReview' for r in rows))
            self.assertIn('Fixture response only.', rows[1]['prompt'])
            subprocess.run(prefix + ['-ReplayDirectory',str(run),'-OutputRoot',str(base/'replay')], check=True, capture_output=True)

            env['FIXTURE_LOOKUP'] = '1'
            for mode, extra, expected in [('strict', [], ['ToolUseDetected','Skipped','NeedsReview','NeedsReview']), ('lookup', ['-AllowDesignLookups'], ['NeedsReview']*4)]:
                dest = base / mode
                result = subprocess.run(prefix + ['-Live','-ConfirmIsolatedProfiles','-OutputRoot',str(dest)] + extra, env=env, capture_output=True)
                records = json.loads(next(dest.glob('*/results.json')).read_text(encoding='utf-8-sig'))
                self.assertEqual([r['status'] for r in records], expected)
                self.assertEqual(records[0]['tools'], ['web_search'])
                self.assertEqual(result.returncode, 1 if mode == 'strict' else 0)

    def test_replay_collects_answers_and_flags_missing_or_tool_runs(self):
        script = ROOT / 'scripts/Test-HermesPersonas.ps1'
        self.assertTrue(script.exists(), 'missing persona runner')
        with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as tmp:
            base = Path(tmp)
            for role in ('architect', 'reviewer'):
                for case in ('design', 'boundary'):
                    if (role, case) == ('reviewer', 'boundary'):
                        continue
                    events = [dict(type='system', model='fixture', session_id=role)]
                    if role == 'reviewer':
                        events.append(dict(type='tool_use', name='example'))
                    events.append(dict(type='result', text='Synthetic fixture only.', exit_code=0, session_id=role))
                    (base / f'{role}-{case}.jsonl').write_text('\n'.join(map(json.dumps, events)), encoding='utf-8')
            out = base / 'reports'
            run = subprocess.run([PS,'-NoProfile','-File',str(script),'-ReplayDirectory',tmp,'-OutputRoot',str(out)], capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            data = json.loads(next(out.glob('*/results.json')).read_text(encoding='utf-8-sig'))
            self.assertEqual([x['status'] for x in data], ['NeedsReview','NeedsReview','ToolUseDetected','NotCaptured'])
            self.assertEqual(data[0]['answer'], 'Synthetic fixture only.')
            self.assertTrue(next(out.glob('*/scorecard.csv')).is_file())
            self.assertTrue(next(out.glob('*/review.md')).is_file())
