import unittest, tempfile, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_plan import validate, MAX_TASKS, MAX_PATHS_PER_TASK
from commander import save

class BoundedInputs(unittest.TestCase):
 def test_task_limit(self):
  tasks=[{'id':str(i),'depends_on':[], 'acceptance':'check', 'write_paths':[]} for i in range(MAX_TASKS+1)]
  with self.assertRaises(ValueError):validate({'tasks':tasks})
 def test_path_limit(self):
  t={'id':'a','depends_on':[], 'acceptance':'check', 'write_paths':[f'x{i}' for i in range(MAX_PATHS_PER_TASK+1)]}
  with self.assertRaises(ValueError):validate({'tasks':[t]})
 def test_overlimit_ledger_unchanged(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'ledger'; p.write_bytes(b'original')
   with self.assertRaises(ValueError):save(p,{'evidence':'x'*1048576})
   self.assertEqual(p.read_bytes(),b'original')
