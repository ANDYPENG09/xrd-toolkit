"""Check local demo pins, files and navigation without contacting GitHub."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TOOLS = {
    'demos/fileconventor/index.html': ('ANDYPENG09/XRD-FileConventor', 'XRD-FileConventor.html'),
    'demos/ordering/index.html': ('ANDYPENG09/XRD-PtCoOrdering', 'index.html'),
    'demos/scherrer/index.html': ('ANDYPENG09/XRD-Scherrer', 'index.html'),
}


class Navigation(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a' and 'href' in dict(attrs):
            self.links.append(dict(attrs)['href'] or '')


def check(manifest, html, sources=None):
    entries = manifest['demos']
    unavailable = []
    if len(entries) != len(TOOLS) or {e['path'] for e in entries} != set(TOOLS):
        raise ValueError('Expected one manifest entry for each of the three tools')
    for entry in entries:
        path = ROOT / entry['path']
        repo, filename = TOOLS[entry['path']]
        if (entry['source_repository'], entry['source_file']) != (repo, filename):
            raise ValueError(f'Wrong source for {path}')
        commit = entry['source_commit']
        if not re.fullmatch(r'[0-9a-f]{40}', commit) or commit == '0' * 40:
            raise ValueError(f'Invalid source commit ID for {repo}')
        if not path.is_file() or path.resolve() != path:
            raise ValueError(f'Missing or indirect demo: {path}')
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != entry['sha256']:
            raise ValueError(f'Stale demo: {path}')
        if sources is not None:
            clone = sources / repo.split('/')[1]
            # Read the pinned blob, never the working tree or a remote URL.
            try:
                original = subprocess.check_output([
                    'git', '--no-lazy-fetch', '-C', str(clone), 'cat-file', 'blob', f'{commit}:{filename}'
                ], stderr=subprocess.PIPE)
            except subprocess.CalledProcessError as error:
                unavailable.append(f'{repo} at {commit}: {error.stderr.decode(errors="replace").strip()}')
                continue
            if data != original:
                raise ValueError(f'Demo differs from {repo} at {commit}')

    nav = Navigation()
    nav.feed(html)
    linked = set()
    for href in nav.links:
        target = urlsplit(href)
        if target.scheme in ('https', 'http', 'mailto') or href.startswith('#'):
            continue
        path = (ROOT / unquote(target.path)).resolve()
        if path.is_dir():
            path = (path / 'index.html').resolve()
        if target.scheme or target.netloc or not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f'Broken local link: {href}')
        linked.add(path.relative_to(ROOT).as_posix())
    if set(TOOLS) - linked:
        raise ValueError(f'Unlinked demos: {sorted(set(TOOLS) - linked)}')
    if unavailable:
        raise ValueError('Missing source blobs. Check local clones and history depth.\n' + '\n'.join(unavailable))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', type=Path, help='Also compare against local source clones containing the pinned commits')
    args = parser.parse_args()
    try:
        check(json.loads((ROOT / 'demo-manifest.json').read_text()), (ROOT / 'index.html').read_text(), args.sources)
    except (ValueError, KeyError, OSError) as error:
        raise SystemExit(str(error)) from error
    print('Verified local demo hashes, source ID format and navigation')
    if args.sources is not None:
        print('Verified exact source blobs against local clones')
