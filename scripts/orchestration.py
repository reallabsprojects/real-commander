"""Offline routing and delegation contracts; no host execution."""
import re
from check_plan import validate
from commander import ROUTES, validate_ledger

SENSITIVE = {'publish', 'network', 'delete', 'install', 'elevate', 'external-write', 'paid'}
PERMISSIONS = SENSITIVE | {'read', 'workspace-write'}

def rank(kind, query, inventory):
    words = set(re.findall(r'[\w-]+', query.casefold()))
    result = []
    for skill in inventory:
        if skill.get('invocation') not in ('hybrid', 'automatic') or skill.get('available') is not True:
            continue
        name = skill['name']
        tags = set(re.findall(r'[\w-]+', ' '.join(skill.get('tags', [])).casefold()))
        score = 10 * (name in ROUTES.get(kind, [])) + 2 * len(words & tags)
        if score:
            result.append({'name': name, 'score': score})
    return sorted(result, key=lambda x: (-x['score'], x['name']))

def dispatch_contract(plan, ledger, approved, max_workers=1, isolated=False):
    """Produce advisory ready-task envelopes; approved must come from trusted host."""
    entries = validate_ledger(plan, ledger)
    if type(isolated) is not bool:
        raise ValueError('isolation must be a boolean host capability')
    if not isinstance(approved, (list, tuple, set, frozenset)) or any(
        not isinstance(p, str) or p not in PERMISSIONS for p in approved
    ):
        raise ValueError('invalid approved permissions')
    approved = set(approved)
    from check_plan import paths, conflict
    # Validate the entire plan, including blocked and dependent tasks. Omitted
    # permissions never imply write approval; an unknown scope may be writable.
    for task in plan['tasks']:
        permissions = task.get('permissions', [])
        if not isinstance(permissions, list) or any(
            not isinstance(p, str) or p not in PERMISSIONS for p in permissions
        ):
            raise ValueError('unknown permission')
        if paths(task) != [] and 'workspace-write' not in permissions:
            raise ValueError('writable or unknown scope requires explicit workspace-write')
    if type(max_workers) is not int or not 1 <= max_workers <= 32:
        raise ValueError('invalid worker budget')
    if any(v['state'] == 'running' for v in entries.values()):
        return []
    ready = []
    for task in plan['tasks']:
        entry = entries[task['id']]
        if entry['state'] not in ('pending', 'blocked') or entry['attempts'] >= 2:
            continue
        if any(entries[d]['state'] != 'verified' for d in task['depends_on']):
            continue
        permissions = task.get('permissions', [])
        if not set(permissions) <= approved:
            continue
        if any(conflict(paths(task), paths(other)) for other in ready):
            continue
        ready.append(task)
        if len(ready) >= (max_workers if isolated else 1):
            break
    return [{'id': t['id'], 'acceptance': t['acceptance'], 'write_paths': t.get('write_paths'), 'permissions': t.get('permissions', []), 'skill': t.get('skill'), 'objective': t.get('objective', t['acceptance'])} for t in ready]
