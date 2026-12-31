"""Synthetic host-side advisory envelope example: no worker or host dispatch."""
from pathlib import Path
import sys, json
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from check_plan import load_strict, validate
from commander import checkpoint, transition
from orchestration import dispatch_contract

def main():
    plan = load_strict(Path(__file__).with_name('plan.json'))
    assert validate(plan)['order'] == ['inspect-fixture', 'review-fixture']
    state = checkpoint(plan)
    assert dispatch_contract(plan, state, [], max_workers=2, isolated=True) == []
    one = dispatch_contract(plan, state, ['read'], max_workers=2, isolated=True)
    assert [x['id'] for x in one] == ['inspect-fixture']
    transition(plan, state, 'inspect-fixture', 'running')
    assert dispatch_contract(plan, state, ['read'], max_workers=2, isolated=True) == []
    transition(plan, state, 'inspect-fixture', 'verified', 'synthetic fixture only')
    two = dispatch_contract(plan, state, ['read'], max_workers=2, isolated=True)
    assert [x['id'] for x in two] == ['review-fixture']
    transition(plan, state, 'review-fixture', 'running')
    transition(plan, state, 'review-fixture', 'verified', 'synthetic review only')
    assert dispatch_contract(plan, state, ['read'], max_workers=2, isolated=True) == []
    print(json.dumps({'fixture':'advisory-envelope-only','ready_first':one[0]['id'],
                      'ready_second':two[0]['id'],'final_status':'both verified in fixture',
                      'workers_executed':0,'host_integration':'UNVERIFIED'},sort_keys=True))
if __name__ == '__main__':
    main()
