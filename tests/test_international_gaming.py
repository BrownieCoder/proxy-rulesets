"""Offline invariants for the InternationalGaming protection in the public template."""

import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_catalog import routing
from public_rules import primary_provider_positions, validate_international_gaming_fallback

PRIMARY = "RULE-SET,InternationalGaming,🎮 国际游戏"
FALLBACK = "RULE-SET,InternationalGaming,REJECT"


class InternationalGamingRules(unittest.TestCase):
    def test_configuration_keeps_security_and_mainland_exception_before_reject_pair(self):
        text = (ROOT / "config/rules.yaml").read_text(encoding="utf-8")
        ordered = yaml.safe_load(text)["rules"]
        self.assertEqual(
            ordered[:6],
            [
                "RULE-SET,Privacy,REJECT",
                "RULE-SET,Hijacking,🚫 Hijacking",
                "DOMAIN,fastcdn.hoyoverse.com,DIRECT",
                PRIMARY,
                FALLBACK,
                "RULE-SET,ChinaGaming,DIRECT",
            ],
        )
        self.assertEqual(ordered.count(PRIMARY), 1)
        self.assertEqual(ordered.count(FALLBACK), 1)
        validate_international_gaming_fallback(ordered)

    def test_catalog_preserves_the_primary_policy_and_the_full_sequence(self):
        ordered, targets = routing(ROOT)
        self.assertEqual(targets["InternationalGaming"], "🎮 国际游戏")
        primary_index = ordered.index(PRIMARY)
        self.assertEqual(ordered[primary_index + 1], FALLBACK)
        rows = [rule.split(",") for rule in ordered]
        self.assertEqual(primary_provider_positions(rows, "InternationalGaming"), [primary_index])
        self.assertEqual(
            primary_provider_positions(rows, "Privacy"), [ordered.index("RULE-SET,Privacy,REJECT")]
        )


if __name__ == "__main__":
    unittest.main()
