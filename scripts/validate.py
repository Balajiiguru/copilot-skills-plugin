#!/usr/bin/env python3
"""Validate plugin structure: every skill has frontmatter + an eval suite,
and every eval suite parses as YAML with graders. Stdlib + PyYAML if present."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def parse_simple_yaml(text: str) -> bool:
    """Fallback check when PyYAML is unavailable: required keys present."""
    return all(k in text for k in ("name:", "tasks:", "graders:", "prompt:"))


def main() -> int:
    plugin = json.loads((ROOT / "plugin.json").read_text())
    errors = []
    try:
        import yaml
    except ImportError:
        yaml = None

    for skill_rel in plugin["skills"]:
        skill_dir = ROOT / skill_rel
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"missing {skill_md}")
            continue
        text = skill_md.read_text()
        if not text.startswith("---") or "name:" not in text or "description:" not in text:
            errors.append(f"{skill_md}: frontmatter must contain name + description")
        eval_yaml = ROOT / "evals" / skill_dir.name / "eval.yaml"
        if not eval_yaml.exists():
            errors.append(f"missing eval suite {eval_yaml}")
            continue
        raw = eval_yaml.read_text()
        if yaml is not None:
            try:
                data = yaml.safe_load(raw)
                assert data["tasks"], "no tasks"
                for task in data["tasks"]:
                    assert task["prompt"] and task["graders"], f"task {task.get('id')} incomplete"
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{eval_yaml}: {exc}")
        elif not parse_simple_yaml(raw):
            errors.append(f"{eval_yaml}: missing required keys")

    if errors:
        print("INVALID plugin:")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK: {len(plugin['skills'])} skills, each with SKILL.md frontmatter + eval suite with graders")
    return 0


if __name__ == "__main__":
    sys.exit(main())
