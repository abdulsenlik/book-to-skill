#!/usr/bin/env python3
"""Snapshot synthesized vault skill text into this fork, preserving local edits."""

import argparse
import hashlib
import json
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def selected_files(root):
    """Include skill text and chapters, with raw and visual source lanes omitted."""
    generated_names = {
        "SKILL.md", "glossary.md", "patterns.md", "cheatsheet.md", "frameworks.md",
        "cases.md", "examples.md", "integration.md", "lead-getters.md", "paid-ads.md",
        "pre-suasion.md", "principles.md", "replication-notes.md", "sources.md",
        "words-index.md", "letters-index.md", "flashes-index.md", "rays-index.md",
    }
    return sorted(
        path for path in root.rglob("*.md")
        if not path.is_symlink()
        and (path.name in generated_names and len(path.relative_to(root).parts) == 1
             or path.relative_to(root).parts[0] in {"chapters", "atlas"})
    )


def synchronize(vault, output):
    import fcntl  # This optional local export utility runs on macOS/Linux.

    output.mkdir(parents=True, exist_ok=True)
    with (output / ".sync.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return snapshot(vault, output)


def snapshot(vault, output):
    manifest_path = output / "manifest.json"
    previous = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    previous_hashes = previous.get("files", {})
    plan, entries, hashes = [], [], {}
    roots = sorted(path.parent for path in vault.rglob("SKILL.md"))
    names = [root.name for root in roots]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate skill folder names require explicit resolution")
    for root in roots:
        # Only the canonical books tree is an input, never a skill mount outside it.
        root.resolve().relative_to(vault.resolve())
        files = selected_files(root)
        for source in files:
            source.resolve().relative_to(root.resolve())
            relative = Path(root.name) / source.relative_to(root)
            target = output / relative
            data = source.read_bytes()
            checksum = digest(data)
            current = None
            if target.exists():
                current = digest(target.read_bytes())
                if current not in {checksum, previous_hashes.get(relative.as_posix())}:
                    raise ValueError(f"Preserving edited snapshot; merge manually: {target}")
            hashes[relative.as_posix()] = checksum
            plan.append((target, data, current))
        text = (root / "SKILL.md").read_text(encoding="utf-8")
        description = next(
            (line.partition(":")[2].strip().strip('"')
             for line in text.splitlines() if line.startswith("description:")), ""
        )
        entries.append({
            "id": root.name,
            "path": f"{root.name}/SKILL.md",
            "source_relative": root.relative_to(vault).as_posix(),
            "description": description,
            "files": len(files),
        })
    # Validate the whole plan before writing. A rerun after interruption is safe.
    for target, data, expected in plan:
        current = digest(target.read_bytes()) if target.exists() else None
        if current != expected:
            raise ValueError(f"Destination changed during sync; merge manually: {target}")
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_suffix(target.suffix + ".tmp")
        temporary.write_bytes(data)
        temporary.replace(target)
    output.mkdir(parents=True, exist_ok=True)
    manifest = {
        "format": 1,
        "scope": "Synthesized Markdown skill text, chapters, and atlas cards",
        "skills": entries,
        "files": hashes,
        "stale_files_preserved": sorted(set(previous_hashes) - set(hashes)),
    }
    temporary = manifest_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(manifest_path)
    rows = ["# Generated skill catalog", "", "Synthesized local book/document skills. "
            "Search names and descriptions, then read the matching SKILL.md and its references.",
            "", "| Skill | Use when |", "|---|---|"]
    rows.extend(
        f"| [{entry['id']}]({entry['path']}) | "
        f"{entry['description'].replace('|', '/')} |" for entry in entries
    )
    (output / "README.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return {"skills": len(entries), "files": len(hashes),
            "stale_files_preserved": len(manifest["stale_files_preserved"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path,
                        default=Path.home() / "senlik/vault/books")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1] / "generated-skills")
    args = parser.parse_args()
    if not args.vault.is_dir():
        parser.error("The canonical book skill directory does not exist")
    print(json.dumps(synchronize(args.vault, args.output)))


if __name__ == "__main__":
    main()
