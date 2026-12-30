import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import sync_upstream


class SyncUpstreamTests(unittest.TestCase):
    def make_source(self, root: Path) -> None:
        for directory in sync_upstream.DIRECTORIES:
            (root / directory).mkdir(parents=True, exist_ok=True)
        (root / "scripts").mkdir(parents=True, exist_ok=True)
        for relative in sync_upstream.FILES:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"source: {relative}\n", encoding="utf-8")
        (root / "agentfiguregallery/cli.py").write_text(
            "upstream cli\n", encoding="utf-8"
        )
        (root / "agentfiguregallery/__init__.py").write_text(
            "__version__ = 'upstream'\n", encoding="utf-8"
        )
        (root / "scripts/install.sh").write_text("upstream installer\n", encoding="utf-8")
        preview = root / "assets/packs/minimal/previews/large.png"
        preview.parent.mkdir(parents=True, exist_ok=True)
        preview.write_bytes(b"preview should not be copied")

    def test_upstream_file_selection_excludes_local_owned_and_large_assets(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            self.make_source(source)

            paths = {path.as_posix() for path in sync_upstream.upstream_files(source)}

            self.assertNotIn("agentfiguregallery/__init__.py", paths)
            self.assertNotIn("scripts/install.sh", paths)
            self.assertNotIn("assets/packs/minimal/previews/large.png", paths)
            self.assertIn("agentfiguregallery/cli.py", paths)

    def test_sync_manifest_rejects_non_string_paths(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = root / sync_upstream.MANIFEST_PATH
            manifest.parent.mkdir(parents=True)
            manifest.write_text(json.dumps({"files": ["safe.py", 4]}), encoding="utf-8")

            with self.assertRaises(ValueError):
                sync_upstream.read_previous_manifest(root)

    def test_sync_removes_only_previously_managed_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            source = base / "source"
            target = base / "target"
            self.make_source(source)
            managed = target / "frontend/reference_gallery/old.js"
            unrelated = target / "docs/local-notes.md"
            managed.parent.mkdir(parents=True)
            unrelated.parent.mkdir(parents=True)
            managed.write_text("old upstream file\n", encoding="utf-8")
            (source / "frontend/reference_gallery/old.js").write_text(
                "old upstream file\n", encoding="utf-8"
            )
            unrelated.write_text("local project file\n", encoding="utf-8")
            (target / sync_upstream.MANIFEST_PATH).parent.mkdir(parents=True)
            (target / sync_upstream.MANIFEST_PATH).write_text(
                json.dumps({"files": ["frontend/reference_gallery/old.js"]}),
                encoding="utf-8",
            )
            (source / "frontend/reference_gallery/old.js").unlink()

            with patch.object(
                sync_upstream.argparse.ArgumentParser,
                "parse_args",
                return_value=type(
                    "Args",
                    (),
                    {"source": source, "root": target, "commit": "test-sha"},
                )(),
            ):
                sync_upstream.main()

            self.assertFalse(managed.exists())
            self.assertEqual(unrelated.read_text(encoding="utf-8"), "local project file\n")
            self.assertEqual(
                (target / sync_upstream.COMMIT_PATH).read_text(encoding="utf-8").strip(),
                "test-sha",
            )


if __name__ == "__main__":
    unittest.main()
