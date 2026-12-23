#!/usr/bin/env python3
"""Validate Bite Pattern AI's prototype objects, sources and dependencies."""
import json
import sys
from collections import Counter
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
errors = []

def read(path):
    p = root / path
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        errors.append(f'{path}: {exc}')
        return {}

b = read('data/bites.json')
s = read('data/sources.json')
o = read('data/obligations.json')
bs = read('schemas/bite.schema.json')
ss = read('schemas/source-pointer.schema.json')
bites, sources = b.get('bites', []), s.get('sources', [])
ids = [v.get('id') for v in bites]
sids = [v.get('id') for v in sources]
for kind, values in [('Bite', ids), ('Source', sids)]:
    errors += [f'Duplicate {kind} ID: {key}' for key, count in Counter(values).items() if count > 1]
bi, si = set(ids), set(sids)
for bite in bites:
    parent = bite.get('id', '')
    try:
        parent_num = int(parent.split(':')[-1])
    except ValueError:
        errors.append(f'Invalid Bite ID {parent}')
        continue
    for dep in bite.get('ingredients', []):
        if dep not in bi:
            errors.append(f'{parent}: missing ingredient {dep}')
        elif int(dep.split(':')[-1]) >= parent_num:
            errors.append(f'{parent}: ingredient {dep} violates fixture dependency order')
    for relation in bite.get('relations', []):
        if relation.get('target') not in bi:
            errors.append(f'{parent}: dangling relation {relation.get("target")}')
    for claim in bite.get('claims', []):
        if claim.get('source') not in si:
            errors.append(f'{parent}: missing evidence pointer {claim.get("source")}')
for source in sources:
    if source.get('locator_status') == 'verified' and not source.get('verbatim_location'):
        errors.append(f'{source.get("id")}: verified source lacks a location')
coverage = o.get('coverage', {})
if coverage.get('registered_source_anchors') != len(sources):
    errors.append('Source count differs from coverage declaration')
if coverage.get('populated_bite_objects') != len(bites):
    errors.append('Bite count differs from coverage declaration')
try:
    from jsonschema import Draft202012Validator
except ImportError:
    print('JSON Schema validation skipped: install jsonschema to enable it.')
else:
    for schema, document, filename in [(bs, b, 'data/bites.json'), (ss, s, 'data/sources.json')]:
        try:
            Draft202012Validator.check_schema(schema)
            for error in Draft202012Validator(schema).iter_errors(document):
                errors.append(f'{filename}: {error.message} at {list(error.path)}')
        except Exception as exc:
            errors.append(f'{filename}: schema validation error {exc}')
print(f'Bites={len(bites)} Sources={len(sources)} Errors={len(errors)}')
for error in errors:
    print('FAIL:', error)
sys.exit(bool(errors))
