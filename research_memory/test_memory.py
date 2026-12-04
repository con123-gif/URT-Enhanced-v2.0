import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from memory import corpus, graph, record, search, validate


class MemoryTest(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(['git', '-C', tmp, *args], stderr=subprocess.DEVNULL).decode().strip()
            git('init'); git('config', 'user.email', 'test@example.invalid'); git('config', 'user.name', 'Test')
            (root/'docs').mkdir(); (root/'docs'/'proof.md').write_text('Prime cone lemma\nExact arithmetic identity\n')
            git('add', '.'); git('commit', '-m', 'source'); ref = git('rev-parse', 'HEAD')
            note = dict(id='cone', project='rh', title='Prime cone', claim='A cone identity', status='conjectured', source=dict(path='docs/proof.md', ref=ref, locator='lines 1-2'), next_step='Check proof', links=['missing'])
            with self.assertRaises(ValueError): record(root, note, False)
            with self.assertRaises(ValueError): validate(dict(note, status='proved'))
            with self.assertRaises(ValueError): validate(dict(note, source=dict(note['source'], ref='main')))
            path = record(root, note, True)
            self.assertTrue(path.exists())
            with self.assertRaises(FileExistsError): record(root, note, True)
            self.assertEqual(len(list(corpus(root))), 1)
            git('add', '.'); git('commit', '-m', 'record')
            (root/'docs'/'private.md').write_text('secret untracked')
            docs = list(corpus(root))
            self.assertEqual(len(docs), 2)
            self.assertEqual(search(docs, 'prime', project='rh')[0]['status'], 'conjectured')
            self.assertEqual(search(docs, 'secret'), [])
            self.assertEqual(graph(docs)['unresolved_links'], [['cone', 'missing']])
            self.assertEqual(json.loads(path.read_text()), note)


if __name__ == '__main__': unittest.main()
