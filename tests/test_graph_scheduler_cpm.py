import json

from graph_scheduler_cpm import cpm_schedule
from graph_scheduler_cpm.cli import main

TASKS = ["a", "b", "c", "d"]
DURATIONS = {"a": 2, "b": 3, "c": 1, "d": 2}
DEPS = {"b": ["a"], "c": ["a"], "d": ["b", "c"]}


def test_cpm_forward_backward_pass():
    result = cpm_schedule(TASKS, DURATIONS, DEPS)
    assert result["duration"] == 7.0
    assert result["critical_path"] == ["a", "b", "d"]
    sched = result["schedule"]
    assert sched["c"]["slack"] == 2.0
    assert sched["b"]["earliest_start"] == 2.0
    assert sched["d"]["latest_start"] == 5.0


def test_cycle_rejected(capsys):
    import pytest

    with pytest.raises(ValueError):
        cpm_schedule(TASKS, DURATIONS, {"b": ["a"], "a": ["b"]})


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["critical_path"] == ["a", "b", "d"]
