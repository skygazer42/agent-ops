import json, time, os, uuid
from pathlib import Path
def mk_run_dir(run_id=None):
    run_id = run_id or time.strftime("%Y%m%d-%H%M%S-")+uuid.uuid4().hex[:6]
    d = Path(f"artifacts/runs/{run_id}"); d.mkdir(parents=True, exist_ok=True); return run_id, d
class JsonlLogger:
    def __init__(self, run_dir): self.fp=open(os.path.join(run_dir,'trace.jsonl'),'a',encoding='utf-8')
    def log(self, **kw): kw.setdefault('ts',time.time()); self.fp.write(json.dumps(kw,ensure_ascii=False)+'\n'); self.fp.flush()
