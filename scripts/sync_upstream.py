#!/usr/bin/env python3
"""Sync selected AgentFigureGallery files without copying its large preview corpus."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


DIRECTORIES = (
    "agentfiguregallery",
    "frontend/reference_gallery",
    "skills/agent-figure-gallery",
    "ExtendAgent",
    "community_pool",
    "examples",
    "manifests",
    "spaces/agentfiguregallery-static",
    "docs/assets",
    "docs/releases",
)

FILES = (
    "docs/AGENT_QUICKSTART.md",
    "docs/COMMUNITY_PACKS.md",
    "docs/DISCOVERY_PLAYBOOK.md",
    "docs/FULL_KB_DISTRIBUTION.md",
    "docs/HF_DATASET_CARD.md",
    "docs/HF_SPACE.md",
    "docs/HF_SYNC.md",
    "docs/HUMAN_PREFERENCE_LOOP.md",
    "docs/LAUNCH.md",
    "docs/P0_ONBOARDING_RETRO.md",
    "docs/PACKAGING_PLAN.md",
    "docs/PYPI_RELEASE.md",
    "docs/REFINEMENT_PLAN.md",
    "docs/RELEASE_ARCHITECTURE.md",
    "docs/RELEASE_CHECKLIST.md",
    "docs/REMOTE_FULL_VALIDATION.md",
    "docs/REMOTE_PREVIEW.md",
    "docs/RESOURCE_STRATEGY.md",
    "docs/TAXONOMY_AND_QUALITY.md",
    "docs/TRUST_AND_INSTALL.md",
    "data/reference_candidate_index.json",
    "data/reference_candidate_facets.json",
)

EXCLUDED = {
    "agentfiguregallery/__init__.py",
    "scripts/install.sh",
    "scripts/sync_upstream.py",
}
MANIFEST_PATH = ".github/upstream-sync-manifest.json"
COMMIT_PATH = "UPSTREAM_SOURCE_COMMIT"


def upstream_files(source_root: Path) -> list[Path]:
    result: set[Path] = set()
    for relative in DIRECTORIES:
        directory = source_root / relative
        if not directory.is_dir():
            raise FileNotFoundError(f"Required upstream directory is missing: {relative}")
        result.update(
            path.relative_to(source_root)
            for path in directory.rglob("*")
            if path.is_file()
        )

    scripts = source_root / "scripts"
    if scripts.is_dir():
        result.update(
            path.relative_to(source_root)
            for path in scripts.iterdir()
            if path.is_file() and path.name != "install.sh"
        )

    for relative in FILES:
        path = source_root / relative
        if not path.is_file():
            raise FileNotFoundError(f"Required upstream file is missing: {relative}")
        result.add(path.relative_to(source_root))

    return sorted(path for path in result if path.as_posix() not in EXCLUDED)


def read_previous_manifest(repository_root: Path) -> set[str]:
    path = repository_root / MANIFEST_PATH
    if not path.exists():
        return set()
    payload = json.loads(path.read_text(encoding="utf-8"))
    paths = payload.get("files")
    if not isinstance(paths, list) or not all(isinstance(item, str) for item in paths):
        raise ValueError(f"Invalid upstream sync manifest: {path}")
    return set(paths)


def source_commit(source_root: Path, explicit: str | None) -> str:
    if explicit:
        return explicit
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=source_root, text=True
    ).strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Checkout of the upstream repository.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--commit", help="Upstream commit SHA (defaults to source checkout HEAD).")
    args = parser.parse_args()

    source_root = args.source.resolve()
    repository_root = args.root.resolve()
    files = upstream_files(source_root)
    old_files = read_previous_manifest(repository_root)
    current_files = {path.as_posix() for path in files}

    for path in files:
        destination = repository_root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_root / path, destination)

    for obsolete in sorted(old_files - current_files):
        relative = Path(obsolete)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Unsafe path in upstream sync manifest: {obsolete}")
        if obsolete in EXCLUDED:
            continue
        destination = repository_root / relative
        if destination.is_file():
            destination.unlink()

    manifest = {
        "upstream": "https://github.com/Dsadd4/AgentFigureGallery",
        "files": sorted(current_files),
    }
    manifest_path = repository_root / MANIFEST_PATH
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    commit = source_commit(source_root, args.commit)
    (repository_root / COMMIT_PATH).write_text(f"{commit}\n", encoding="utf-8")
    print(f"Synced {len(files)} upstream files at {commit}")
    print("Large reference previews and personal preference files are excluded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
