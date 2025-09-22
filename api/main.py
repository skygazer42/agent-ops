from fastapi import FastAPI
from pydantic import BaseModel
import anyio
from orchestrators.single_loop import run_task
app=FastAPI(title='Agent Ops Playbook')
class RunReq(BaseModel): task:str; max_steps:int=8
@app.get('/health') 
def health(): return {'status':'ok'}
@app.post('/agent/run')
def agent_run(req: RunReq):
    run_id, run_dir = anyio.run(run_task, req.task, req.max_steps)
    return {'run_id': run_id, 'artifact_dir': str(run_dir)}
