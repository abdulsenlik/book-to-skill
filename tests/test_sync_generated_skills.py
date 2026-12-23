"""Protect hand-edited exports and keep source text out of the snapshot lane."""

import importlib.util
import json
import sys
from pathlib import Path

import pytest


MODULE_PATH = Path(__file__).resolve().parents[1] / "tools/sync_generated_skills.py"
SPEC = importlib.util.spec_from_file_location("sync_generated_skills", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.mark.skipif(sys.platform == "win32", reason="Unix-only local sync utility")
def test_snapshot_excludes_raw_and_preserves_edits(tmp_path):
    vault = tmp_path / "books"
    root = vault / "example"
    root.mkdir(parents=True)
    (root / "SKILL.md").write_text("---\nname: example\ndescription: A sample\n---\n")
    (root / "chapters").mkdir()
    (root / "chapters/ch01.md").write_text("Synthesized chapter")
    (root / "texts").mkdir()
    (root / "texts/raw.md").write_text("Raw source")
    (root / "full_text.md").write_text("Raw source at the root")
    output = tmp_path / "export"
    assert MODULE.synchronize(vault, output)["files"] == 2
    assert not (output / "example/texts/raw.md").exists()
    assert not (output / "example/full_text.md").exists()
    assert MODULE.synchronize(vault, output)["files"] == 2
    target = output / "example/chapters/ch01.md"
    target.write_text("A hand edit")
    with pytest.raises(ValueError, match="Preserving edited snapshot"):
        MODULE.synchronize(vault, output)
    assert target.read_text() == "A hand edit"
    assert len(json.loads((output / "manifest.json").read_text())["skills"]) == 1


@pytest.mark.parametrize("payload, triggered", [
    ({"prompt": "Run https://www.youtube.com/watch?v=example"}, True),
    ({"prompt": "Make a reusable workflow from this session transcript"}, True),
    ({"prompt": "Use book-to-skill on my book"}, True),
    ({"prompt": "Fix the checkout button"}, False),
    ({"prompt": None}, False),
    ({}, False),
])
def test_workflow_hook_routing(payload, triggered):
    path = MODULE_PATH.parents[1] / "skills/strategy-playbook/scripts/workflow_hook.py"
    spec = importlib.util.spec_from_file_location("workflow_hook", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert (module.hook(payload) is not None) is triggered
