import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RULE_PATH = ROOT / "rules" / "registry_run_keys.yml"
FIXTURES = ROOT / "tests" / "fixtures"


def load_rule():
    with RULE_PATH.open(encoding="utf-8") as file:
        return yaml.safe_load(file)


def load_event(filename):
    with (FIXTURES / filename).open(encoding="utf-8") as file:
        return json.load(file)


def matches(rule, event):
    detection = rule["detection"]
    selection = detection["selection"]

    if event.get("EventID") != selection["EventID"]:
        return False

    target = str(event.get("TargetObject", "")).lower()
    paths = selection["TargetObject|contains"]

    return any(path.lower() in target for path in paths)


def test_registry_rule_metadata():
    rule = load_rule()

    assert rule["logsource"]["category"] == "registry_set"
    assert rule["logsource"]["product"] == "windows"
    assert rule["level"] == "medium"
    assert "attack.t1547.001" in rule["tags"]


def test_run_key_write_is_detected():
    rule = load_rule()
    event = load_event("registry_run_key_positive.json")

    assert matches(rule, event)


def test_unrelated_registry_write_is_not_detected():
    rule = load_rule()
    event = load_event("registry_run_key_negative.json")

    assert not matches(rule, event)
