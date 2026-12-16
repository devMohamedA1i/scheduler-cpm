# graph-scheduler-cpm

Critical Path Method scheduler computing earliest/latest times, slack, and the critical path for project networks. A Python package for graph algorithms, solvers, and knowledge graphs that runs locally, with a test suite designed to pass completely offline.

## Problem

Schedules slip on the driving path. Forward/backward passes surface earliest starts, slack per task, and the zero-slack critical chain to manage.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Demo schedule:

```bash
graph-scheduler-cpm --json
```

3. Custom project file:

```bash
graph-scheduler-cpm project.json --json
```

## Architecture

Forward pass relaxes earliest finishes in topo order; backward pass sets latest starts from successors. Slack = LS − ES; critical tasks have zero slack and form the project duration.

## Usage

```python
from graph_scheduler_cpm import cpm_schedule

result = cpm_schedule(tasks, durations, deps)
print(result["critical_path"])
```

CLI flags: optional positional `problem`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
