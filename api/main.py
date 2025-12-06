from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import anyio
from orchestrators.single_loop import run_task
from telemetry.reader import load_run

app=FastAPI(title='Agent Ops Playbook')


class RunReq(BaseModel):
    task:str
    max_steps:int=8


@app.get('/health')
def health():
    return {'status':'ok'}


@app.post('/agent/run')
def agent_run(req: RunReq):
    run_id, run_dir, summary = anyio.run(run_task, req.task, req.max_steps)
    return {'run_id': run_id, 'artifact_dir': str(run_dir), 'summary': summary}


@app.get('/agent/run/{run_id}')
def agent_run_detail(run_id: str):
    try:
        summary, trace = load_run(run_id)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail='run not found')
    return {'run_id': run_id, 'summary': summary, 'trace': trace}
