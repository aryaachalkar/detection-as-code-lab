import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RULE_PATH = ROOT / "rules" / "powershell_encoded_command.yml"
FIXTURES = ROOT / "tests" / "fixtures"


def load_event(filename):
    with open(FIXTURES / filename, encoding="utf-8") as file:
        return json.load(file)


def matches_rule(event, rule):
    detection = rule["detection"]

    image_suffix = detection["selection_img"]["Image|endswith"]
    flags = detection["selection_flag"]["CommandLine|contains"]

    image = event["Image"].lower()
    command = event["CommandLine"].lower()

    image_match = image.endswith(image_suffix.lower())
    flag_match = any(flag.lower() in command for flag in flags)

    return image_match and flag_match


def test_sigma_rule_metadata():
    rule = yaml.safe_load(RULE_PATH.read_text(encoding="utf-8"))

    for field in ("title", "id", "logsource", "detection", "level", "tags"):
        assert field in rule

    assert "attack.t1059.001" in rule["tags"]


def test_encoded_command_is_detected():
    rule = yaml.safe_load(RULE_PATH.read_text(encoding="utf-8"))
    event = load_event("encoded_command.json")

    assert matches_rule(event, rule)


def test_benign_powershell_is_not_detected():
    rule = yaml.safe_load(RULE_PATH.read_text(encoding="utf-8"))
    event = load_event("benign_powershell.json")

    assert not matches_rule(event, rule)
