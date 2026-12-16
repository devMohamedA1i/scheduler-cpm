"""Critical Path Method (CPM) project scheduling."""

from __future__ import annotations

from collections import deque


def _topo(tasks, deps):
    indegree = {t: 0 for t in tasks}
    adjacency = {t: [] for t in tasks}
    for task, preds in (deps or {}).items():
        for pred in preds:
            adjacency.setdefault(str(pred), []).append(str(task))
            indegree[str(task)] = indegree.get(str(task), 0) + 1
            indegree.setdefault(str(pred), 0)
    ready = deque(sorted([t for t, d in indegree.items() if d == 0]))
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for nxt in sorted(adjacency.get(node, [])):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)
        ready = deque(sorted(ready))
    return order, adjacency


def cpm_schedule(tasks, durations, dependencies):
    """tasks: [ids]; durations: {id: days}; dependencies: {task: [preds]}"""
    durations = durations or {}
    deps = {str(k): [str(v) for v in vals] for k, vals in (dependencies or {}).items()}
    all_tasks = [str(t) for t in tasks or []]
    for task, preds in deps.items():
        if task not in all_tasks:
            all_tasks.append(task)
        for pred in preds:
            if pred not in all_tasks:
                all_tasks.append(pred)
    order, _adjacency = _topo(all_tasks, deps)
    if len(order) != len(set(all_tasks)):
        raise ValueError("dependency cycle detected")
    earliest_start = {}
    earliest_finish = {}
    for task in order:
        preds = deps.get(task, [])
        es = max([earliest_finish[p] for p in preds], default=0.0)
        earliest_start[task] = es
        earliest_finish[task] = es + float(durations.get(task, 1))
    project_duration = max(earliest_finish.values(), default=0.0)
    latest_finish = {}
    latest_start = {}
    for task in reversed(order):
        successors = [t for t, preds in deps.items() if task in preds]
        lf = min([latest_start[s] for s in successors], default=project_duration)
        latest_finish[task] = lf
        latest_start[task] = lf - float(durations.get(task, 1))
    schedule = {}
    for task in all_tasks:
        slack = latest_start[task] - earliest_start[task]
        schedule[task] = {
            "duration": float(durations.get(task, 1)),
            "earliest_start": earliest_start[task],
            "earliest_finish": earliest_finish[task],
            "latest_start": latest_start[task],
            "latest_finish": latest_finish[task],
            "slack": round(slack, 10),
            "critical": abs(slack) < 1e-9,
        }
    critical = [t for t in order if schedule[t]["critical"]]
    return {"schedule": schedule, "duration": project_duration, "critical_path": critical}
