"""Check demo provenance hashes and local tool navigation."""
from pathlib import Path
import hashlib
import json
import re
ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT/'demo-manifest.json').read_text())
for entry in manifest['demos']:
    path = ROOT/entry['path']
    assert path.is_file(), f'Missing demo: {path}'
    assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], f'Stale demo: {path}'
    assert re.fullmatch(r'[0-9a-f]{40}', entry['source_commit']), 'Expected immutable source commit'
for href in re.findall(r'href="([^"]+)"', (ROOT/'index.html').read_text()):
    if href.startswith(('https:', 'http:', '#', 'mailto:')):
        continue
    path = ROOT/href
    assert path.is_file() or (path/'index.html').is_file(), f'Broken local link: {href}'
print('All demo hashes, source commits and local navigation targets verified')
