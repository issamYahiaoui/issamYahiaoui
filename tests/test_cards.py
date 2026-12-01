import sys
import unittest
import xml.dom.minidom
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from cards import END, START, THEMES, card, grid, replace_block, wrap  # noqa: E402

ENTRY = {"repo": "demo-repo", "emoji": "🧪", "display": "Demo & <Test>", "pitch": "word " * 60, "language": "Go", "wave": 1}


class CardsTest(unittest.TestCase):
    def test_wrap_caps_lines_and_marks_truncation(self):
        lines = wrap("word " * 60)
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[-1].endswith("…"))
        self.assertTrue(all(len(line) <= 58 for line in lines))
        self.assertEqual(wrap("short pitch"), ["short pitch"])

    def test_card_is_valid_svg_and_escapes_text(self):
        for theme in THEMES.values():
            svg = card(ENTRY, public=False, t=theme)
            xml.dom.minidom.parseString(svg)  # raises if unescaped & or < slipped through
            self.assertIn("Building", svg)
        self.assertIn("Public", card(ENTRY, public=True, t=THEMES["light"]))

    def test_private_repos_are_not_linked(self):
        self.assertNotIn("<a href", grid("me", [ENTRY], {"demo-repo": False}))
        self.assertIn('<a href="https://github.com/me/demo-repo">', grid("me", [ENTRY], {"demo-repo": True}))

    def test_replace_block_is_idempotent(self):
        readme = f"a\n{START}\nold\n{END}\nb\n"
        once = replace_block(readme, "new\n")
        self.assertEqual(replace_block(once, "new\n"), once)


if __name__ == "__main__":
    unittest.main()
