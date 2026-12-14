import tempfile, unittest, sqlite3
from contextlib import closing
from pathlib import Path
from migration import migrate, customer, digest
class MigrationTests(unittest.TestCase):
    def test_normal(self):
        with tempfile.TemporaryDirectory() as d:
            r=migrate(d); self.assertTrue(r['verified']); self.assertEqual(r['target'],10000); self.assertEqual(r['source_sha256'],r['target_sha256'])
    def test_failure_and_retry(self):
        with tempfile.TemporaryDirectory() as d:
            r=migrate(d,True); self.assertTrue(r['verified']); self.assertEqual(r['waves'][2]['attempts'],2)
    def test_rerun_and_unique_ids(self):
        with tempfile.TemporaryDirectory() as d:
            migrate(d); r=migrate(d); self.assertTrue(r['verified'])
            with closing(sqlite3.connect(Path(d)/'target.db')) as db: self.assertEqual(db.execute('SELECT COUNT(DISTINCT id) FROM customers').fetchone()[0],10000)
    def test_digest_changes(self):
        self.assertNotEqual(digest([customer(1)]),digest([customer(2)]))
if __name__=='__main__': unittest.main()
