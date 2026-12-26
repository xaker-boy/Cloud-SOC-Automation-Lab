import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from integrations.preview import preview

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


class MappingTests(unittest.TestCase):
    def setUp(self):
        self.event = load("ssh.json")

    def test_matches_documented_output(self):
        self.assertEqual(preview(self.event), load("expected.json"))

    def test_other_agent(self):
        self.event["agent"]["id"] = "999"
        self.assertIsNone(preview(self.event))

    def test_unlisted_rule(self):
        self.event["rule"]["id"] = "5402"
        self.assertIsNone(preview(self.event))

    def test_reference_repeatable_and_distinct(self):
        reference = preview(self.event)["sourceRef"]
        self.assertEqual(reference, preview(load("ssh.json"))["sourceRef"])
        self.event["id"] = "demo-002"
        self.assertNotEqual(reference, preview(self.event)["sourceRef"])

    def test_private_fields_stay_out(self):
        marker = "DO_NOT_FORWARD"
        self.event.update(full_log=marker, data={"srcip": marker})
        self.event["agent"]["name"] = marker
        self.event["rule"]["description"] = marker
        self.assertNotIn(marker, json.dumps(preview(self.event)))

    def test_rejects_unexpected_identifiers(self):
        for value in [None, "raw-identifier", "demo-1 extra", 17]:
            self.event["id"] = value
            with self.assertRaises(ValueError):
                preview(self.event)

    def test_broken_inputs(self):
        for data in [None, [], {}, {"agent": {}, "rule": "bad"}]:
            with self.assertRaises(ValueError):
                preview(data)

    def test_lab_rule_is_accepted(self):
        rule = ET.parse(ROOT / "configurations" / "bmi-demo.xml").find("rule")
        self.assertEqual(rule.findtext("match"), "BMI_SOC_OK")
        self.event["rule"]["id"] = int(rule.attrib["id"])
        self.assertEqual(preview(self.event)["severity"], 1)


if __name__ == "__main__":
    unittest.main()
