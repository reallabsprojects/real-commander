import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from orchestration import rank, dispatch_contract
from commander import checkpoint
class RoutingTests(unittest.TestCase):
 def setUp(self):
  self.p={'tasks':[{'id':'a','depends_on':[],'acceptance':'test','write_paths':['a'],'permissions':['read','workspace-write']},{'id':'b','depends_on':[],'acceptance':'test','write_paths':['b'],'permissions':['publish','workspace-write']}]}; self.l=checkpoint(self.p)
 def test_rank(self):
  self.assertEqual(rank('bug','python',[{'name':'tdd','available':True,'invocation':'hybrid','tags':['python']}]),[{'name':'tdd','score':12}])
 def test_manual(self):
  self.assertEqual(rank('bug','python',[{'name':'tdd','available':True,'invocation':'manual','tags':['python']}]),[])
 def test_permission(self): self.assertEqual([x['id'] for x in dispatch_contract(self.p,self.l,['read','workspace-write'],2,True)],['a'])
 def test_serial(self): self.assertEqual(len(dispatch_contract(self.p,self.l,['read','publish','workspace-write'],2,False)),1)
 def test_parallel(self): self.assertEqual(len(dispatch_contract(self.p,self.l,['read','publish','workspace-write'],2,True)),2)
 def test_conflict(self):
  self.p['tasks'][1]['write_paths']=['a/sub']; self.l=checkpoint(self.p)
  self.assertEqual(len(dispatch_contract(self.p,self.l,['read','publish','workspace-write'],2,True)),1)
