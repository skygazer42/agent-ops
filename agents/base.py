from dataclasses import dataclass
from typing import List
@dataclass
class Step: thought:str; action:str; input:str; observation:str|None=None
class Agent:
    async def step(self, task:str)->Step: raise NotImplementedError
    async def run(self, task:str, max_steps:int=8):
        steps:List[Step]=[]
        for _ in range(max_steps):
            s=await self.step(task); steps.append(s)
            if s.action=='finish': break
        return steps
