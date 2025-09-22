import re, anyio
from runtime.llm import LLMClient
from tools.registry import get_tool
from .base import Step, Agent
FINISH_PAT=re.compile(r'(?i)^finish\s*:?(.*)$')
ACT_PAT=re.compile(r'(?i)^action\s*:(.*?)\n?input\s*:(.*)$', re.S)
class ReactAgent(Agent):
    def __init__(self): self.llm=LLMClient()
    async def think(self, task:str, ctx:str)->str:
        sys='Respond as either: "Finish: <answer>" or "Action: <tool>\nInput: <input>".'
        msgs=[{'role':'system','content':sys},{'role':'user','content':f'Task: {task}\nContext:\n{ctx}'}]
        return self.llm.complete(msgs)
    async def step(self, task:str)->Step:
        thought=await self.think(task,'')
        if '(no-llm)' in thought:
            if re.search(r'[0-9][0-9 +\-*/().]*', task): action,ainput='calculator', re.findall(r'[0-9][0-9 +\-*/().]*', task)[0]
            elif re.search(r'介绍|是什么|how|what|why|关注点', task, re.I): action,ainput='local_search', task
            else: return Step(thought=thought, action='finish', input='', observation='Done.')
        else:
            mF=FINISH_PAT.search(thought.strip()); mA=ACT_PAT.search(thought.strip())
            if mF: return Step(thought=thought, action='finish', input=mF.group(1).strip(), observation='Done.')
            action, ainput = (mA.group(1).strip(), mA.group(2).strip()) if mA else ('local_search', task)
        try:
            with anyio.move_on_after(30):
                obs=get_tool(action).run(ainput).content
        except Exception as e:
            obs=f'Tool error: {e}'
        return Step(thought=thought, action=action, input=ainput, observation=obs)
