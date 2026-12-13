import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
INCLUDE = re.compile(r"<!-- openpack:include ([^\s]+) -->")


class CoordinationPassCompositionTest(unittest.TestCase):
    def test_coordinator_entry_points_reach_the_canonical_pass_once(self):
        manifest = json.loads((ROOT / "openpack.json").read_text())
        self.assertIn({"type": "fragments", "path": "fragments"}, manifest["provides"])

        def included_paths(path, ancestors=()):
            self.assertNotIn(path, ancestors, "include cycle")
            self.assertTrue((ROOT / path).is_file(), path)
            yield path
            for child in INCLUDE.findall((ROOT / path).read_text()):
                yield from included_paths(child, (*ancestors, path))

        for entry in ("roles/coordinator/AGENTS.md", "skills/coordinator/SKILL.md"):
            with self.subTest(entry=entry):
                paths = list(included_paths(entry))
                self.assertEqual(1, paths.count("fragments/coordination-pass.md"))
                self.assertEqual(1, paths.count("fragments/delegation.md"))


if __name__ == "__main__":
    unittest.main()
