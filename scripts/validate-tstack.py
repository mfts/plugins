#!/usr/bin/env python3
"""Check both marketplace registrations and the shared tstack skill package."""
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/tstack'


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return json.loads(path.read_text())


versions = set()
for host, catalog_path in [('codex', '.agents/plugins/marketplace.json'),
                           ('claude', '.claude-plugin/marketplace.json')]:
    catalog = read(ROOT / catalog_path)
    require(catalog['name'] == 'mftstack', f'{host}: wrong marketplace ID')
    entries = [p for p in catalog['plugins'] if p['name'] == 'tstack']
    require(len(entries) == 1, f'{host}: expected one tstack entry')
    source = entries[0]['source']
    if host == 'codex':
        require(source['source'] == 'local', 'expected a local Codex plugin')
        source = source['path']
    require((ROOT / source).resolve() == PLUGIN, f'{host}: wrong plugin source')
    manifest = read(PLUGIN / f'.{host}-plugin/plugin.json')
    require(manifest['name'] == 'tstack', f'{host}: wrong plugin name')
    require((PLUGIN / manifest['skills']).resolve() == PLUGIN / 'skills', f'{host}: wrong skills path')
    versions.add(manifest['version'])
require(len(versions) == 1, 'plugin versions differ across hosts')
require(re.fullmatch('[0-9a-f]{40}', read(PLUGIN / 'UPSTREAM.json')['commit']), 'missing upstream commit')
require((PLUGIN / 'LICENSE').is_file(), 'missing upstream license')

skills = {p.parent.name: p for p in (PLUGIN / 'skills').glob('*/SKILL.md')}
required = {'catch-up', 'modernize', 'takeover', 'file-pr', 'babysit-pr', 'leaving-pr-comments'}
require(required <= skills.keys(), f'missing skills: {required - skills.keys()}')
for name, path in skills.items():
    text = path.read_text()
    header = re.match(r'---\n(.*?)\n---\n', text, re.S)
    require(header and f'name: {name}' in header[1].splitlines(), f'{path}: invalid skill name')
    require(re.search(r'^description: .+', header[1], re.M), f'{path}: missing description')
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if '://' not in link:
            target = (path.parent / link.split('#')[0]).resolve()
            require(PLUGIN in target.parents and target.is_file(), f'{path}: broken package link {link}')

helper = PLUGIN / 'skills/babysit-pr/scripts/pr-wait'
subprocess.run([helper, '--help'], check=True, stdout=subprocess.DEVNULL)
print(f'Validated tstack for Codex and Claude Code: {len(skills)} skills, links and pr-wait.')
