import sys, unittest, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from commander import *
from check_plan import conflict
class Tests(unittest.TestCase):
 def setUp(self):
  self.p={'tasks':[{'id':'a','depends_on':[],'acceptance':'test','write_paths':['src/a']},{'id':'b','depends_on':['a'],'acceptance':'test','write_paths':['src/b']}]}; self.l=checkpoint(self.p)
 def test_route(self): self.assertEqual(route('bug',['tdd']),['tdd'])
 def test_unknown(self): self.assertEqual(route('other',['tdd']),[])
 def test_order(self): self.assertEqual(validate(self.p)['batches'],[['a'],['b']])
 def test_dependency(self):
  with self.assertRaises(ValueError): transition(self.p,self.l,'b','running')
 def test_evidence(self):
  transition(self.p,self.l,'a','running')
  with self.assertRaises(ValueError): transition(self.p,self.l,'a','verified')
 def test_success(self):
  transition(self.p,self.l,'a','running'); transition(self.p,self.l,'a','verified','test output'); transition(self.p,self.l,'b','running'); self.assertEqual(self.l['tasks']['b']['state'],'running')
 def test_retry(self):
  for _ in range(2): transition(self.p,self.l,'a','running'); transition(self.p,self.l,'a','blocked')
  with self.assertRaises(ValueError): transition(self.p,self.l,'a','running')
 def test_changed(self):
  self.p['max_tasks']=3
  with self.assertRaises(ValueError): transition(self.p,self.l,'a','running')
 def test_save(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'ledger'; save(p,self.l); self.assertEqual(json.loads(p.read_text()),self.l)
 def test_conflict(self): self.assertTrue(conflict([('src',)],[('src','a')]))
 def test_cycle(self):
  self.p['tasks'][0]['depends_on']=['b']
  with self.assertRaises(ValueError): validate(self.p)
 def test_path(self):
  self.p['tasks'][0]['write_paths']=['../escape']
  with self.assertRaises(ValueError): validate(self.p)
