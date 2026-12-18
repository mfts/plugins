#!/usr/bin/env python3
"""Check both review-kit packages and their shared read-only reviewer definitions."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'review-kit'
errors = []


def require(ok, message):
    if not ok:
        errors.append(message)


def frontmatter(path):
    match = re.match(r'---\n(.*?)\n---\n', path.read_text(), re.S)
    require(match is not None, f'{path}: missing frontmatter')
    return match[1] if match else ''


def load_plugin(host, catalog_path):
    manifest = json.loads((PLUGIN / f'.{host}-plugin/plugin.json').read_text())
    require(manifest['name'] == 'review-kit', f'{host}: wrong plugin name')
    skills_dir = PLUGIN / manifest['skills']
    require(skills_dir.is_dir(), f'{host}: skills path missing')
    catalog = json.loads((ROOT / catalog_path).read_text())
    entries = [p for p in catalog['plugins'] if p['name'] == 'review-kit']
    require(len(entries) == 1, f'{host}: expected one review-kit marketplace entry')
    for entry in entries:
        source = entry['source']
        if host == 'codex':
            require(source['source'] == 'local', 'expected a local Codex source')
            source = source['path']
        require((ROOT / source).resolve() == PLUGIN, f'{host}: wrong marketplace path')
    return manifest, {p.parent.name: p for p in skills_dir.glob('*/SKILL.md')}


manifest, skills = load_plugin('claude', '.claude-plugin/marketplace.json')
codex, codex_skills = load_plugin('codex', '.agents/plugins/marketplace.json')
require(manifest['version'] == codex['version'], 'review-kit versions differ')
require(skills.keys() == codex_skills.keys(), 'review-kit skills differ across hosts')

agents = {}
for rel in manifest.get('agents', []):
    path = PLUGIN / rel
    require(path.is_file(), f'missing registered agent {rel}')
    if not path.is_file():
        continue
    header = frontmatter(path)
    name = re.search(r'^name: (.+)$', header, re.M)
    require(name and name[1] == path.stem, f'{path}: agent name must match file name')
    require(re.search(r'^description: .+', header, re.M), f'{path}: missing description')
    tools = re.search(r'^tools: (.+)$', header, re.M)
    require(tools is not None, f'{path}: reviewer agent must declare tools')
    if tools:
        declared = {t.strip() for t in tools[1].split(',')}
        require(not declared & {'Edit', 'Write', 'MultiEdit', 'NotebookEdit'}, f'{path}: reviewer agent must be read-only')
    agents[path.stem] = path

require({'review-security', 'thermo-nuclear-code-quality-review'} <= skills.keys(), 'missing skills')
for name, path in skills.items():
    header = frontmatter(path)
    text = path.read_text()
    require(f'name: {name}\n' in header + '\n', f'{path}: invalid skill name')
    require(re.search(r'^description: .+', header, re.M), f'{path}: missing description')
    require(re.search(r'^argument-hint: .+', header, re.M), f'{path}: missing argument-hint')
    require('$ARGUMENTS' in text, f'{path}: does not read $ARGUMENTS')
    for section in ('task ledger', 'Completion check', '--fix', 'Retry rules'):
        require(section in text, f'{path}: missing "{section}" section')
    used = set(re.findall(r'subagent_type: "review-kit:([a-z-]+)"', text))
    require(used and used <= agents.keys(), f'{path}: launches an unregistered agent {used - agents.keys()}')
    if name not in codex_skills:
        continue
    peer = codex_skills[name]
    header = frontmatter(peer)
    require(f'name: {name}' in header.splitlines(), f'{peer}: invalid skill name')
    require(re.search(r'^description: .+', header, re.M), f'{peer}: missing description')
    body = peer.read_text()
    require(not re.search(r'\$ARGUMENTS|subagent_type|TaskCreate|TodoWrite', body), f'{peer}: Claude-only instructions')
    rubrics = set(re.findall(r'\]\(\.\./\.\./agents/([a-z-]+)\.md\)', body))
    require(rubrics == used, f'{peer}: mismatched reviewer')
    require('](../workflow.md)' in body, f'{peer}: missing Codex workflow link')
    metadata = peer.parent / 'agents/openai.yaml'
    require(metadata.is_file() and re.search(r'^\s*allow_implicit_invocation: false$', metadata.read_text(), re.M),
            f'{peer}: expected explicit invocation')

for path in PLUGIN.rglob('*.md'):
    prose = re.sub(r'```.*?```', '', path.read_text(), flags=re.S)
    for link in re.findall(r'\]\(([^\s)]+)(?:\s+"[^"]*")?\)', prose):
        target = link.split('#')[0]
        if not target or '://' in target or target.startswith(('/', 'mailto:')):
            continue
        require((path.parent / target).exists(), f'{path.relative_to(ROOT)}: broken link {target}')

for message in errors:
    print(f'error: {message}')
print('review-kit valid' if not errors else f'{len(errors)} error(s)')
sys.exit(1 if errors else 0)
