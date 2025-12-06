import json
from pathlib import Path
from typing import Iterable, List, Tuple

RUN_BASE = Path('artifacts/runs')


def _as_path(run_dir_or_id) -> Path:
    p = Path(run_dir_or_id)
    if p.exists():
        return p
    candidate = RUN_BASE / str(run_dir_or_id)
    if not candidate.exists():
        raise FileNotFoundError(f'Run dir not found: {run_dir_or_id}')
    return candidate


def load_trace(run_dir_or_id) -> List[dict]:
    run_dir = _as_path(run_dir_or_id)
    fp = run_dir / 'trace.jsonl'
    if not fp.exists():
        return []
    return [json.loads(line) for line in fp.read_text(encoding='utf-8').splitlines() if line.strip()]


def summarize_trace(trace: List[dict], task: str | None = None) -> dict:
    steps = len(trace)
    total_latency = sum(item.get('latency', 0.0) for item in trace)
    actions = [item.get('action', '') for item in trace]
    finish_reason = 'unknown'
    if steps == 0:
        finish_reason = 'no_steps'
    elif actions and actions[-1] == 'finish':
        finish_reason = 'finish'
    return {
        'task': task,
        'steps': steps,
        'actions': actions,
        'total_latency': total_latency,
        'avg_latency': (total_latency / steps) if steps else 0.0,
        'finish_reason': finish_reason,
    }


def load_summary(run_dir_or_id) -> dict:
    run_dir = _as_path(run_dir_or_id)
    fp = run_dir / 'summary.json'
    if fp.exists():
        return json.loads(fp.read_text(encoding='utf-8'))
    trace = load_trace(run_dir)
    summary = summarize_trace(trace)
    fp.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    return summary


def load_run(run_dir_or_id) -> Tuple[dict, List[dict]]:
    return load_summary(run_dir_or_id), load_trace(run_dir_or_id)


def list_runs(limit: int | None = None) -> Iterable[dict]:
    if not RUN_BASE.exists():
        return []
    runs = sorted([p for p in RUN_BASE.iterdir() if p.is_dir()], key=lambda p: p.stat().st_mtime, reverse=True)
    if limit:
        runs = runs[:limit]
    for rd in runs:
        summary = load_summary(rd)
        summary['run_id'] = rd.name
        yield summary
