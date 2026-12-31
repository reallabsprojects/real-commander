"""Validate task DAG and suggest conservative batches; never execute tasks."""
import json
import sys
import re
import unicodedata
from graphlib import TopologicalSorter, CycleError
from pathlib import PurePosixPath

MAX_JSON_BYTES = 1_048_576
MAX_TASKS = 128
MAX_PATHS_PER_TASK = 16
MAX_PATH_CHARS = 512
MAX_ID_CHARS = 128
MAX_ACCEPTANCE_CHARS = 4096
def load_strict(path):
    """Read one bounded UTF-8 JSON document without ambiguous object keys."""
    def object_pairs(pairs):
        out = {}
        for key, value in pairs:
            if key in out:
                raise ValueError("duplicate JSON key")
            out[key] = value
        return out
    def no_constants(_value):
        raise ValueError("nonfinite JSON constant")
    with open(path, "rb") as stream:
        raw = stream.read(MAX_JSON_BYTES + 1)
    if len(raw) > MAX_JSON_BYTES:
        raise ValueError("JSON input exceeds 1 MiB")
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=object_pairs, parse_constant=no_constants)
        # Reject overflow such as 1e999, not just Python JSON NaN/Inf constants.
        json.dumps(value, allow_nan=False)
        return value
    except (UnicodeError, RecursionError) as exc:
        raise ValueError("invalid or deeply nested JSON") from exc

def paths(task):
    raw = task.get('write_paths')
    if raw is None:
        return None
    if not isinstance(raw, list) or len(raw) > MAX_PATHS_PER_TASK:
        raise ValueError('write_paths must be a list')
    out = []
    for p in raw:
        if not isinstance(p, str) or not p or len(p) > MAX_PATH_CHARS or '\\' in p or ':' in p or '\x00' in p:
            raise ValueError('invalid write path')
        q = PurePosixPath(p)
        if q.is_absolute() or '..' in q.parts or not q.parts:
            raise ValueError('unsafe write path')
        # Use a portable lexical subset rather than scheduling names that alias on
        # Win32 (trailing periods/spaces and device names). This is not a realpath check.
        reserved = r'(?:con|prn|aux|nul|com[1-9¹²³]|lpt[1-9¹²³]|conin\$|conout\$)'
        for part in q.parts:
            if part.endswith(('.', ' ')) or re.search(r'[<>"|?*\x00-\x1f]', part):
                raise ValueError('nonportable write path')
            if re.fullmatch(reserved, part.split('.', 1)[0].rstrip(' '), re.IGNORECASE):
                raise ValueError('reserved device write path')
        out.append(tuple(unicodedata.normalize('NFC', x).casefold() for x in q.parts))
    return out

def conflict(a, b):
    return a is None or b is None or any(x[:len(y)] == y or y[:len(x)] == x for x in a for y in b)

def validate(plan):
    if not isinstance(plan, dict) or not isinstance(plan.get('tasks'), list) or not plan['tasks']:
        raise ValueError('tasks must be a nonempty list')
    limit = plan.get('max_tasks', len(plan['tasks']))
    if type(limit) is not int or limit < 1 or len(plan['tasks']) > min(limit, MAX_TASKS):
        raise ValueError('task budget exceeded or invalid')
    graph, scopes = {}, {}
    for task in plan['tasks']:
        if not isinstance(task, dict):
            raise ValueError('invalid task')
        key, deps, acceptance = (task.get(k) for k in ('id', 'depends_on', 'acceptance'))
        if not isinstance(key, str) or not key.strip() or len(key) > MAX_ID_CHARS or key in graph:
            raise ValueError('invalid or duplicate ID')
        if not isinstance(deps, list) or len(deps) > MAX_TASKS or any(not isinstance(d, str) for d in deps):
            raise ValueError('invalid dependencies')
        if not isinstance(acceptance, str) or not acceptance.strip() or len(acceptance) > MAX_ACCEPTANCE_CHARS:
            raise ValueError('missing acceptance')
        graph[key], scopes[key] = deps, paths(task)
    if any(d not in graph for deps in graph.values() for d in deps):
        raise ValueError('unknown dependency')
    order = list(TopologicalSorter(graph).static_order())
    done, batches = set(), []
    while len(done) < len(graph):
        batch = []
        for k in order:
            if k not in done and set(graph[k]) <= done and not any(conflict(scopes[k], scopes[j]) for j in batch):
                batch.append(k)
        batches.append(batch)
        done.update(batch)
    return {'order': order, 'batches': batches}

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('usage: check_plan.py PLAN.json')
        print(json.dumps(validate(load_strict(sys.argv[1]))))
    except (ValueError, OSError, CycleError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
