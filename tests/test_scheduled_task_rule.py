import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RULE_PATH = ROOT / "rules" / "scheduled_task_creation.yml"
FIXTURES = ROOT / "tests" / "fixtures"


def load_rule():
    with RULE_PATH.open(encoding="utf-8") as file:
        return yaml.safe_load(file)


def load_event(filename):
    with (FIXTURES / filename).open(encoding="utf-8") as file:
        return json.load(file)


def matches(rule, event):
    selection = rule["detection"]["selection"]

    image = str(event.get("Image", "")).lower()
    command = str(event.get("CommandLine", "")).lower()

    image_match = image.endswith(
        selection["Image|endswith"].lower()
    )
    command_match = (
        selection["CommandLine|contains"].lower() in command
    )

    return image_match and command_match


def test_scheduled_task_rule_metadata():
    rule = load_rule()

    assert rule["logsource"]["category"] == "process_creation"
    assert rule["logsource"]["product"] == "windows"
    assert "attack.t1053.005" in rule["tags"]


def test_scheduled_task_creation_is_detected():
    rule = load_rule()
    event = load_event("scheduled_task_positive.json")

    assert matches(rule, event)


def test_unrelated_command_is_not_detected():
    rule = load_rule()
    event = load_event("scheduled_task_negative.json")

    assert not matches(rule, event)