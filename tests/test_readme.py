import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from readme import projects, releases, replace_block  # noqa: E402

ENTRY = {"repo": "demo-repo", "emoji": "🧪", "display": "Demo", "pitch": "Does one thing.", "language": "Go"}
GROUPS = [{"name": "Tools", "repos": [ENTRY]}]


class ReadmeTest(unittest.TestCase):
    def test_private_repos_are_not_linked(self):
        self.assertNotIn("https://github.com/me/demo-repo", projects("me", GROUPS, set()))
        self.assertIn("(soon)", projects("me", GROUPS, set()))
        self.assertIn("[Demo](https://github.com/me/demo-repo)", projects("me", GROUPS, {"demo-repo"}))

    def test_releases_newest_first_and_capped(self):
        items = [
            {"display": "Demo", "tag": f"v0.{i}.0", "url": f"u{i}", "published_at": f"2026-11-{10 + i:02d}T00:00:00Z"}
            for i in range(9)
        ]
        lines = releases(items).splitlines()
        self.assertEqual(len(lines), 6)
        self.assertTrue(lines[0].startswith("- [Demo v0.8.0](u8) · Nov 18, 2026"))
        self.assertEqual(releases([]), "_Nothing released yet._\n")

    def test_replace_block_is_idempotent(self):
        readme = "a\n<!-- X:START -->\nold\n<!-- X:END -->\nb\n"
        once = replace_block(readme, "X", "new\n")
        self.assertEqual(replace_block(once, "X", "new\n"), once)
        with self.assertRaises(AssertionError):
            replace_block("no markers", "X", "new\n")


if __name__ == "__main__":
    unittest.main()
