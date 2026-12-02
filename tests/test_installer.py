import importlib.util,tempfile,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('installer',Path(__file__).resolve().parents[1]/'scripts/install.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class InstallerTests(unittest.TestCase):
    def test_preview_apply_rollback(self):
        with tempfile.TemporaryDirectory() as d:
            h=Path(d);p=h/'.codex/AGENTS.md'
            m.install(h,'codex','vision');self.assertFalse(p.exists())
            result=m.install(h,'codex','vision',True);self.assertIn('VISION',p.read_text())
            m.rollback(h,Path(result['receipt']),True);self.assertFalse(p.exists())
    def test_unmanaged(self):
        with tempfile.TemporaryDirectory() as d:
            h=Path(d);p=h/'.codex/AGENTS.md';p.parent.mkdir();p.write_text('original')
            with self.assertRaises(ValueError):m.install(h,'codex','vision',True)
            self.assertEqual(p.read_text(),'original')
    def test_modified(self):
        with tempfile.TemporaryDirectory() as d:
            h=Path(d);r=m.install(h,'codex','vision',True);Path(r['target']).write_text('changed')
            with self.assertRaises(ValueError):m.rollback(h,Path(r['receipt']),True)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d,tempfile.TemporaryDirectory() as o:
            h=Path(d);(h/'.codex').symlink_to(o,target_is_directory=True)
            with self.assertRaises(ValueError):m.install(h,'codex','vision',True)
