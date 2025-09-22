import time
from telemetry.logger import mk_run_dir, JsonlLogger
from agents.react_agent import ReactAgent
async def run_task(task:str, max_steps:int=8):
    run_id, run_dir = mk_run_dir()
    log = JsonlLogger(run_dir)
    agent = ReactAgent()
    for i in range(1, max_steps+1):
        t0=time.time(); s=await agent.step(task); latency=time.time()-t0
        log.log(step=i, thought=s.thought, action=s.action, input=s.input, observation=s.observation, latency=latency)
        if s.action=='finish': break
    return run_id, run_dir
