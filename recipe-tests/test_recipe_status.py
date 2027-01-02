"""Progress declarations create extra chapters in c2j. Result status is workflow data."""
from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


def recipe_nodes(node):
    yield node
    for child in node.get("sequence", []):
        yield from recipe_nodes(child)
    for child in node.get("state", {}).get("states", {}).values():
        yield from recipe_nodes(child)
    for child in node.get("parallel", {}).get("branches", []):
        yield from recipe_nodes(child)
    for child in node.get("defs", {}).values():
        yield from recipe_nodes(child)


class RecipeStatus(unittest.TestCase):
    def test_no_progress_declarations(self):
        files = list(ROOT.glob("*.yaml")) + list(ROOT.glob("*.yml"))
        for folder in ("recipes", ".c2/recipes", "examples/build-hooks", "examples/authoring/recipes"):
            files.extend(p for p in (ROOT / folder).rglob("*") if p.suffix in (".yaml", ".yml"))
        for path in sorted(files):
            with self.subTest(recipe=path.relative_to(ROOT)):
                for node in recipe_nodes(yaml.safe_load(path.read_text())):
                    self.assertNotIn("status", node.keys(), node.get("id", "unnamed node"))
