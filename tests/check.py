"""Offline package checks and synthetic arithmetic. No model or runtime access."""
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
CASES = (ROOT / "tests/scenarios.md").read_text(encoding="utf-8")


def screen(margin, fixed, target, hours, shared, per_unit):
    if min(fixed, target, hours, shared, per_unit) < 0:
        raise ValueError("Negative input")
    needed = math.ceil((fixed + target) / margin) if margin > 0 else None
    capacity = None if hours < shared else (
        math.floor((hours - shared) / per_unit) if per_unit else math.inf
    )
    return needed, capacity


class Package(unittest.TestCase):
    def test_header(self):
        start, meta, body = SKILL.split("---", 2)
        self.assertEqual(start, "")
        self.assertIn("name: business-foresight\n", meta)
        self.assertIn("license: MIT", meta)
        self.assertTrue(0 < len(re.search(r"description: (.+)", meta)[1]) <= 1024)
        self.assertLess(len(body.splitlines()), 500)
        version = re.search(r'version: "([0-9.]+)"', meta)[1]
        self.assertIn("## " + version + " ", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_links(self):
        for file in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((file.parent / link).is_file(), link)
        for ref in (ROOT / "references").glob("*.md"):
            self.assertIn("references/" + ref.name, SKILL)

    def test_runtime(self):
        for folder in ("references", "templates"):
            for file in (ROOT / folder).rglob("*"):
                if file.is_file():
                    self.assertEqual(file.suffix, ".md")
                    self.assertNotRegex(file.read_text(encoding="utf-8"), r"(?i)<script|!\[|https?://")
        self.assertNotRegex(SKILL, r"(?i)<script|!\[|https?://")
        self.assertIn("offline assessment", SKILL)

    def test_scenarios(self):
        for label in ("STOP","WATCH","REFRAME","VALIDATE","PILOT CANDIDATE","BUILD CANDIDATE"):
            self.assertIn("- " + label, SKILL)
            self.assertIn("| " + label + " |", CASES)
        self.assertIn("Inconclusive", CASES)
        self.assertIn("Do not transmit", CASES)

    def test_margin(self):
        self.assertEqual(screen(13, 60, 100, 25, 5, 2), (13, 10))
        self.assertEqual(screen(0, 20, 0, 12, 2, 0), (None, math.inf))
        self.assertEqual(screen(-1, 5, 5, 1, 2, 1), (None, None))
        with self.assertRaises(ValueError):
            screen(1, 1, 1, 1, 1, -1)

    def test_cohort(self):
        accounts, seats, free = 3, 4, 15
        self.assertEqual(accounts * (30 + seats * 5) + free * 2, 180)
        self.assertEqual(-40 + accounts * seats * 10, 80)

    def test_math(self):
        self.assertEqual(math.ceil(1.96**2 * 0.25 / 0.10**2), 97)
        self.assertAlmostEqual(5 * .2, 1)
        self.assertEqual(20 / 200, .1)


    def test_family(self):
        separate = 4 * (3 * 10 - 50)
        merged = 4 * 3 * 10 - 50
        self.assertEqual((separate, merged), (-80, 70))

    def test_reference_and_unit(self):
        self.assertEqual(240 / 8, 30)
        yearly = 5 * 12
        self.assertEqual((420 + 0) / yearly, 7)
        self.assertGreater(8 * yearly, 420)

    def test_unfinished(self):
        self.assertEqual(10 + 4 * 6, 34)

    def test_increment_guidance(self):
        text = (ROOT / "references/increments.md").read_text(encoding="utf-8")
        for heading in ("Quick screen", "Families", "Unfinished"):
            self.assertIn("## " + heading, text)
        self.assertIn("Silence is not permission", SKILL)
        self.assertIn("neither a forecast nor a ceiling",
                      (ROOT / "references/economics.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
