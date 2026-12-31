"""Synthetic offline contract regressions; no worker or host action."""
import sys, unittest, unicodedata
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from commander import checkpoint, transition, validate_ledger
from check_plan import validate
from orchestration import dispatch_contract

def task(i, paths, permissions=None, deps=None):
    t={'id':i,'depends_on':deps or [],'acceptance':'synthetic plan','write_paths':paths}
    if permissions is not None:t['permissions']=permissions
    return t

class HardeningTests(unittest.TestCase):
    def test_windows_aliases_rejected(self):
        for bad in ['src/file.', 'src/file ', 'src/NUL.txt', 'src/COM1.log', 'src/LPT².txt',
                    'src/bad?name', 'src/control\x1f', 'src/CONOUT$', 'src/CON .txt']:
            with self.subTest(path=bad), self.assertRaises(ValueError):
                validate({'tasks':[task('a',['src/file']),task('b',[bad])]})
    def test_unicode_case_aliases_serialized(self):
        p={'tasks':[task('a',['src/Café']),task('b',['SRC/'+unicodedata.normalize('NFD','café')])]}
        self.assertEqual(validate(p)['batches'],[['a'],['b']])
    def test_unapproved_or_undeclared_writes(self):
        for scope in [['src/file'],None]:
            p={'tasks':[task('a',scope,['read'])]}
            with self.assertRaises(ValueError):dispatch_contract(p,checkpoint(p),['read'],1,False)
            p={'tasks':[task('a',scope)]}
            with self.assertRaises(ValueError):dispatch_contract(p,checkpoint(p),[],1,False)
        p={'tasks':[task('a',['src/file'],['workspace-write'])]}
        self.assertEqual(dispatch_contract(p,checkpoint(p),['read'],1,False),[])
    def test_read_only_explicit_empty_scope(self):
        p={'tasks':[task('a',[],['read']),task('b',[],['read'])]}
        self.assertEqual(len(dispatch_contract(p,checkpoint(p),['read'],2,True)),2)
    def test_isolation_requires_real_boolean(self):
        p={'tasks':[task('a',['src/a'],['workspace-write']),task('b',['src/b'],['workspace-write'])]}
        for bad in ['false','true',1,None]:
            with self.assertRaises(ValueError):dispatch_contract(p,checkpoint(p),['workspace-write'],2,bad)
        self.assertEqual(len(dispatch_contract(p,checkpoint(p),['workspace-write'],2,False)),1)
        self.assertEqual(len(dispatch_contract(p,checkpoint(p),['workspace-write'],2,True)),2)
    def test_host_approval_collection(self):
        p={'tasks':[task('a',[],['read'])]}
        for bad in ['read',{'read':True},[{'read':True}],['unknown']]:
            with self.assertRaises(ValueError):dispatch_contract(p,checkpoint(p),bad)
    def test_non_ready_permissions_are_validated(self):
        p={'tasks':[task('a',[],['read']),task('b',[],[{}],['a'])]}
        with self.assertRaises(ValueError):dispatch_contract(p,checkpoint(p),['read'])
    def test_overlapping_running_records_denied(self):
        p={'tasks':[task('a',['src']),task('b',['SRC/file']),task('c',['elsewhere'])]}
        l=checkpoint(p);transition(p,l,'a','running')
        with self.assertRaises(ValueError):transition(p,l,'b','running')
        self.assertEqual(l['tasks']['b']['attempts'],0)
        transition(p,l,'c','running')
        self.assertEqual(l['tasks']['c']['state'],'running')
    def test_corrupt_ledger_denied(self):
        p={'tasks':[task('a',[]),task('b',[],deps=['a'])]}
        for entry in [{'state':'verified','attempts':1},
                      {'state':'pending','attempts':-1},
                      {'state':'running','attempts':True},
                      {'state':'running','attempts':3}]:
            l=checkpoint(p);l['tasks']['a']=entry
            with self.assertRaises(ValueError):validate_ledger(p,l)
        l=checkpoint(p);l['tasks']['b']={'state':'running','attempts':1}
        with self.assertRaises(ValueError):validate_ledger(p,l)
        l=checkpoint(p);l['tasks']['extra']={'state':'pending','attempts':0}
        with self.assertRaises(ValueError):validate_ledger(p,l)
if __name__=='__main__':unittest.main()
