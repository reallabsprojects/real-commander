"""Offline planning and checkpoint utilities. No worker execution or network."""
import argparse, hashlib, json, os, tempfile, re
from pathlib import Path
from check_plan import validate, paths, conflict, load_strict, MAX_JSON_BYTES

ROUTES = {'bug': ['diagnose','triage','tdd'], 'feature':['tdd','design-an-interface'], 'review':['code-review'], 'architecture':['improve-codebase-architecture'], 'skill':['write-a-skill']}
def route(kind, installed):
    return [s for s in ROUTES.get(kind, []) if s in installed]
def fingerprint(plan):
    return hashlib.sha256(json.dumps(plan,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def checkpoint(plan):
    validate(plan)
    return {'fingerprint':fingerprint(plan),'tasks':{t['id']:{'state':'pending','attempts':0} for t in plan['tasks']}}
def validate_ledger(plan, ledger):
    """Check record consistency, not truth of evidence or host authorization."""
    validate(plan)
    if not isinstance(ledger, dict) or ledger.get('fingerprint') != fingerprint(plan):
        raise ValueError('plan changed or invalid ledger')
    entries = ledger.get('tasks')
    ids = {t['id'] for t in plan['tasks']}
    if not isinstance(entries, dict) or set(entries) != ids:
        raise ValueError('ledger task mismatch')
    for key, entry in entries.items():
        if not isinstance(entry, dict):
            raise ValueError('invalid ledger entry')
        state, attempts = entry.get('state'), entry.get('attempts')
        if state not in ('pending', 'running', 'blocked', 'verified'):
            raise ValueError('invalid ledger state')
        if type(attempts) is not int or not 0 <= attempts <= 2 or (state == 'pending') != (attempts == 0):
            raise ValueError('invalid attempt count')
        if state == 'verified' and not (isinstance(entry.get('evidence'), str) and entry['evidence'].strip()):
            raise ValueError('verified evidence required')
    running = []
    for task in plan['tasks']:
        state = entries[task['id']]['state']
        if state != 'pending' and any(entries[d]['state'] != 'verified' for d in task['depends_on']):
            raise ValueError('ledger dependency not verified')
        if state == 'running':
            scope = paths(task)
            if any(conflict(scope, other) for other in running):
                raise ValueError('overlapping running scopes')
            running.append(scope)
    return entries

def transition(plan, ledger, task, state, evidence=None):
    entries = validate_ledger(plan, ledger)
    if task not in entries:
        raise ValueError('unknown task')
    entry = entries[task]
    allowed = {'pending':['running'], 'running':['blocked','verified'], 'blocked':['running'], 'verified':[]}
    if state not in allowed[entry['state']]:
        raise ValueError('invalid transition')
    if state == 'running':
        target = next(t for t in plan['tasks'] if t['id'] == task)
        if any(entries[d]['state'] != 'verified' for d in target['depends_on']):
            raise ValueError('dependency not verified')
        if any(other['id'] != task and entries[other['id']]['state'] == 'running'
               and conflict(paths(target), paths(other)) for other in plan['tasks']):
            raise ValueError('overlapping running scopes')
        if entry['attempts'] >= 2:
            raise ValueError('retry budget exhausted')
        entry['attempts'] += 1
    if state == 'verified' and not (isinstance(evidence, str) and evidence.strip()):
        raise ValueError('evidence required')
    entry.update(state=state, evidence=evidence)
    return ledger

def save(path, data, *, exclusive=False):
    encoded = json.dumps(data, indent=2, allow_nan=False).encode('utf-8')
    if len(encoded) > MAX_JSON_BYTES:
        raise ValueError('ledger exceeds 1 MiB')
    path=Path(path)
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f: f.write(encoded); f.flush(); os.fsync(f.fileno())
        if exclusive:
            # Atomic no-clobber publication; fail closed if unsupported.
            os.link(tmp,path)
        else:
            os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    r=sub.add_parser('route'); r.add_argument('kind',choices=ROUTES); r.add_argument('installed',nargs='*')
    i=sub.add_parser('init'); i.add_argument('plan'); i.add_argument('ledger')
    t=sub.add_parser('transition'); t.add_argument('plan'); t.add_argument('ledger'); t.add_argument('task'); t.add_argument('state'); t.add_argument('--evidence')
    a=p.parse_args()
    if a.cmd=='route': print(json.dumps(route(a.kind,a.installed))); return
    try:
        plan=load_strict(a.plan)
        if a.cmd=='init':
            save(a.ledger,checkpoint(plan),exclusive=True)
        else:
            ledger=load_strict(a.ledger); save(a.ledger,transition(plan,ledger,a.task,a.state,a.evidence))
    except (ValueError, OSError) as exc:
        p.error(str(exc))
if __name__=='__main__': main()
