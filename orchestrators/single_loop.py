import json, time
from pathlib import Path
from telemetry.logger import mk_run_dir, JsonlLogger
from agents.react_agent import ReactAgent

def _write_summary(run_dir: Path, task: str, steps: list, total_latency: float, finish_reason: str):
    avg_latency = total_latency / len(steps) if steps else 0.0
    summary = {
        'task': task,
        'steps': len(steps),
        'actions': [s['action'] for s in steps],
        'total_latency': total_latency,
        'avg_latency': avg_latency,
        'finish_reason': finish_reason,
    }
    Path(run_dir, 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    return summary

async def run_task(task:str, max_steps:int=8):
    run_id, run_dir = mk_run_dir()
    log = JsonlLogger(run_dir)
    agent = ReactAgent()
    steps = []
    total_latency = 0.0
    finish_reason = 'max_steps'
    for i in range(1, max_steps+1):
        t0=time.time(); s=await agent.step(task); latency=time.time()-t0
        entry = {'step': i, 'thought': s.thought, 'action': s.action, 'input': s.input, 'observation': s.observation, 'latency': latency}
        log.log(**entry)
        steps.append(entry)
        total_latency += latency
        if s.action=='finish':
            finish_reason = 'finish'
            break
    summary = _write_summary(run_dir, task, steps, total_latency, finish_reason)
    return run_id, run_dir, summary
