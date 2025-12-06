import yaml, anyio
from pathlib import Path
from orchestrators.single_loop import run_task
def main():
    spec=yaml.safe_load(Path('eval/tasks/sample.yaml').read_text(encoding='utf-8'))
    ok=tot=0
    for t in spec.get('tasks',[]):
        run_id, run_dir, summary = anyio.run(run_task, t['prompt'], 8)
        trace = Path(run_dir,'trace.jsonl').read_text(encoding='utf-8')
        suc = t['expect_contains'] in trace
        ok+=1 if suc else 0; tot+=1
        print(f"{t['id']}: {'OK' if suc else 'FAIL'} -> {run_dir}")
        print(f"  steps={summary['steps']} total_latency={summary['total_latency']:.3f}s finish={summary['finish_reason']}")
    print(f"Result: {ok}/{tot}")
if __name__=='__main__': main()
