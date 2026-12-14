"""Only the exact checksum-bound helper bundle can reach execution."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('native_codeql_bundle', Path(__file__).resolve().parents[1] / 'scripts/ci/check-codeql.py')
BUNDLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUNDLE)


class BundleTests(unittest.TestCase):
    def setUp(self):
        self.files = {name: ('fixture ' + name).encode() for name in BUNDLE.FILES}
        self.manifest = {'version': 1, 'files': {name: hashlib.sha256(data).hexdigest() for name, data in self.files.items()}}

    def fetch(self, root, manifest=None, mutate=None):
        contents = json.dumps(self.manifest if manifest is None else manifest).encode()
        def get(name):
            if name == 'scripts/native-codeql-tools.json':
                return contents
            data = self.files[name]
            return mutate(name, data) if mutate else data
        with patch.object(BUNDLE, 'MANIFEST_SHA', hashlib.sha256(contents).hexdigest()):
            BUNDLE.fetch_tools(root, get)

    def test_exact_files_preserve_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fetch(root)
            self.assertEqual({str(p.relative_to(root)): p.read_bytes() for p in root.rglob('*') if p.is_file()}, self.files)

    def test_unverified_manifest_and_changed_helper_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with self.assertRaises(ValueError):
                BUNDLE.fetch_tools(root, lambda _: b'changed manifest')
            with self.assertRaises(ValueError):
                self.fetch(root, mutate=lambda name, data: data + b'changed')

    def test_manifest_cannot_add_or_escape_files(self):
        for extra in ('../escape.py', 'scripts/other.py'):
            manifest = json.loads(json.dumps(self.manifest))
            manifest['files'][extra] = 'a' * 64
            with self.subTest(extra=extra), tempfile.TemporaryDirectory() as directory:
                with self.assertRaises(ValueError):
                    self.fetch(Path(directory), manifest)
                self.assertFalse(list(Path(directory).rglob('*')))


if __name__ == '__main__':
    unittest.main()
