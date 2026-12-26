"""Offline Wazuh-to-TheHive mapping for the bundled synthetic fixtures."""
import argparse
import json
import re
import sys
from pathlib import Path

# Only fixed descriptions reach the preview. Do not echo original log fields.
RULES = {
    "5712": (2, "Repeated SSH attempts for an unknown user"),
    "2502": (2, "Repeated authentication failures"),
    "100998": (1, "Agent connectivity test"),
    "100999": (1, "Integration test"),
}


def preview(event):
    """Return an address-free example alert or None for a filtered event."""
    if not isinstance(event, dict):
        raise ValueError("Expected a JSON object")
    agent, rule = event.get("agent"), event.get("rule")
    if not isinstance(agent, dict) or not isinstance(rule, dict):
        raise ValueError("Missing agent or rule")
    rid = str(rule.get("id"))
    if agent.get("id") != "001" or rid not in RULES:
        return None
    event_id = event.get("id")
    if not isinstance(event_id, str) or not re.fullmatch(r"demo-[0-9]{1,6}", event_id):
        raise ValueError("Use synthetic identifiers only")
    severity, label = RULES[rid]
    return {
        "type": "wazuh",
        "source": "Wazuh",
        "sourceRef": f"001-{rid}-{event_id}",
        "title": f"[Wazuh] {rid} | {label}",
        "description": "Synthetic event for offline review.",
        "severity": severity,
        "tlp": 2,
        "pap": 1,
        "tags": ["agent:lab-endpoint", f"rule:{rid}"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    args = parser.parse_args()
    try:
        event = json.loads(args.fixture.read_text(encoding="utf-8-sig"))
        result = preview(event)
    except (OSError, ValueError, RecursionError):
        print("Cannot read fixture. Check the sample format.", file=sys.stderr)
        return 2
    print(json.dumps(result if result else {"status": "skipped"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
