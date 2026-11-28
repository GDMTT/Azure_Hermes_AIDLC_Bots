"""Exercise the public PowerShell CLI with an offline Hermes protocol fixture."""
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PS = shutil.which('powershell') or shutil.which('pwsh')


@unittest.skipUnless(os.name == 'nt' and PS, 'Windows PowerShell fixture')
class GenericRunnerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')); self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        (self.path/'fixture.py').write_text('''import json, sys
from pathlib import Path
args = sys.argv[1:]; bot = args[args.index('--profile')+1]; prompt = Path(args[args.index('--query-file')+1]).read_text(encoding='utf-8')
resume = args[args.index('--resume')+1] if '--resume' in args else 'fresh'
if prompt == 'ERROR': sys.exit(7)
print(json.dumps(dict(type='result', exit_code=0, session_id='sid-'+bot, text=bot+'|'+resume+'|'+prompt)))
''', encoding='utf-8')
        (self.path/'hermes.cmd').write_text(f'@echo off\n"{sys.executable}" "%~dp0fixture.py" %*\n')
        self.env = dict(os.environ, PATH=tmp.name+os.pathsep+str(Path(os.environ['SystemRoot'])/'System32'))

    def invoke(self, *args):
        return subprocess.run([PS,'-NoProfile','-File',str(ROOT/'scripts/Test-HermesPersonas.ps1'),*map(str,args)], cwd=self.path, env=self.env, capture_output=True, text=True)

    def test_single_stdout(self):
        r = self.invoke('-Bot','new-role','-Prompt','What is missing?'); self.assertEqual(r.returncode,0,r.stderr); self.assertEqual(r.stdout.strip(),'new-role|fresh|What is missing?')

    def test_batch_conversation(self):
        prompts=['First, "quoted"\nsecond line','separate','Continue','ERROR','After error','Still independent']
        with (self.path/'source.csv').open('w',newline='',encoding='utf-8-sig') as f:
            writer=csv.writer(f); writer.writerow(['bot','prompt']); writer.writerows(zip(['a','b','a','a','a','b'],prompts))
        r=self.invoke('-SourceCsv','source.csv','-Conversation','-ResultsCsv','out.csv'); self.assertNotEqual(r.returncode,0)
        with (self.path/'out.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
        self.assertEqual([x['status'] for x in rows],['OK','OK','OK','Error','Skipped','OK']); self.assertEqual(rows[0]['answer'].replace('\r\n','\n'),'a|fresh|'+prompts[0]); self.assertEqual(rows[2]['answer'],'a|sid-a|Continue'); self.assertEqual(rows[5]['answer'],'b|sid-b|Still independent')

    def test_single_csv_and_no_clobber(self):
        r=self.invoke('-Bot','qa','-Prompt','Check','-ResultsCsv','out.csv'); self.assertEqual(r.returncode,0,r.stderr); p=self.path/'out.csv'; original=p.read_bytes(); self.assertNotEqual(self.invoke('-Bot','qa','-Prompt','Again','-ResultsCsv','out.csv').returncode,0); self.assertEqual(p.read_bytes(),original)
