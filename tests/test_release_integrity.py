"""Private synthetic CLI regression fixtures; no worker execution."""
import json, subprocess, sys, tempfile, pathlib, unittest, os
ROOT=pathlib.Path(__file__).resolve().parents[1]
def cli(script,*args):
 return subprocess.run([sys.executable,str(ROOT/'scripts'/script),*map(str,args)],capture_output=True,text=True,check=False)
GOOD='{"tasks":[{"id":"a","depends_on":[],"acceptance":"synthetic","write_paths":[]}]}'
class Integrity(unittest.TestCase):
 def reject_input(self,raw):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d); p=root/'plan.json'; l=root/'ledger.json'; p.write_text(raw,encoding='utf-8')
   self.assertNotEqual(cli('check_plan.py',p).returncode,0)
   self.assertNotEqual(cli('commander.py','init',p,l).returncode,0)
   self.assertFalse(l.exists())
   self.assertEqual(p.read_text(encoding='utf-8'),raw)
 def test_duplicate_plan_key(self):
  self.reject_input('{"max_tasks":1,"max_tasks":2,'+GOOD[1:])
 def test_duplicate_nested_key(self):
  self.reject_input(GOOD.replace('"id":"a"','"id":"discarded","id":"a"'))
 def test_nonfinite_json(self):
  self.reject_input('{"unused":NaN,'+GOOD[1:])
 def test_duplicate_ledger_does_not_rewrite(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);p=root/'plan';l=root/'ledger';p.write_text(GOOD)
   self.assertEqual(cli('commander.py','init',p,l).returncode,0)
   raw=l.read_text().replace('"state": "pending"','"state": "verified","state":"pending"')
   l.write_text(raw); self.assertNotEqual(cli('commander.py','transition',p,l,'a','running').returncode,0)
   self.assertEqual(l.read_text(),raw)
 @unittest.skipUnless(hasattr(os,'symlink') and os.name!='nt','POSIX fixture; Windows unverified')
 def test_dangling_ledger_link_is_not_clobbered(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);p=root/'plan';l=root/'ledger';p.write_text(GOOD)
   l.symlink_to(root/'missing')
   self.assertNotEqual(cli('commander.py','init',p,l).returncode,0)
   self.assertTrue(l.is_symlink()); self.assertFalse((root/'missing').exists())
 def test_normal_roundtrip(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);p=root/'plan';l=root/'ledger';p.write_text(GOOD)
   self.assertEqual(cli('commander.py','init',p,l).returncode,0)
   self.assertEqual(cli('commander.py','transition',p,l,'a','running').returncode,0)
   self.assertEqual(cli('commander.py','transition',p,l,'a','verified','--evidence','fixture').returncode,0)
   self.assertEqual(json.loads(l.read_text())['tasks']['a']['state'],'verified')

 def test_numeric_overflow(self):
  self.reject_input('{"unused":1e999,'+GOOD[1:])
 def test_oversized_json(self):
  self.reject_input(GOOD+' '*(1_048_576))
 def test_malformed_utf8(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'plan';l=pathlib.Path(d)/'ledger';p.write_bytes(b'\xff')
   self.assertNotEqual(cli('check_plan.py',p).returncode,0);self.assertNotEqual(cli('commander.py','init',p,l).returncode,0);self.assertFalse(l.exists())
