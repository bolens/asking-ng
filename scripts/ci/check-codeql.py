#!/usr/bin/env python3
"""Run the immutable shared native CodeQL bundle without publication credentials."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import urllib.request

COMMIT = '5a2d1b061011e855f8c8f392433132b4f495c0d2'
MANIFEST_SHA = '555fe6e38193e5b58c2bb92db7655ab21f87c5de8bfb16ef2d67c132dcf8e62b'
FILES = {'scripts/ci/run-native-codeql.sh', 'scripts/ci/run-native-command.py',
         'scripts/ci/native_process.py', 'scripts/ci/archive-reports.py', 'scripts/native-reports.py'}
LIMIT = 256 * 1024


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def download(name):
    url = f'https://raw.githubusercontent.com/bolens/.github/{COMMIT}/{name}'
    with urllib.request.build_opener(NoRedirect).open(url, timeout=30) as response:
        data = response.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError('Native helper exceeds download budget')
    return data


def fetch_tools(root, get=download):
    contents = get('scripts/native-codeql-tools.json')
    if hashlib.sha256(contents).hexdigest() != MANIFEST_SHA:
        raise ValueError('Shared CodeQL manifest checksum mismatch')
    manifest = json.loads(contents)
    if (manifest.get('version') != 1 or not isinstance(manifest.get('files'), dict)
            or set(manifest['files']) != FILES):
        raise ValueError('Unexpected native CodeQL bundle inventory')
    for name, digest in manifest['files'].items():
        if not isinstance(digest, str) or not re.fullmatch('[0-9a-f]{64}', digest):
            raise ValueError('Invalid native helper digest')
        data = get(name)
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError('Native helper checksum mismatch')
        file = root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        with file.open('xb') as stream:
            stream.write(data)


def main():
    with tempfile.TemporaryDirectory(prefix='native-codeql-tools-') as directory:
        root = Path(directory)
        fetch_tools(root)
        environment = {**os.environ, 'NATIVE_CODEQL_REPO': '27'}
        return subprocess.run(['bash', str(root / 'scripts/ci/run-native-codeql.sh'), 'actions'],
                              env=environment, timeout=3300, check=False).returncode


if __name__ == '__main__':
    raise SystemExit(main())
