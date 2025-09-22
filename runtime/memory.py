from dataclasses import dataclass, field
from typing import List, Dict, Any
@dataclass
class Message: role:str; content:str; meta:Dict[str,Any]=field(default_factory=dict)
class BufferMemory:
    def __init__(self, max_len:int=50): self.messages:List[Message]=[]; self.max_len=max_len
    def add(self, role, content, **meta): self.messages.append(Message(role,content,meta)); 
        # trim
        self.messages[:] = self.messages[-self.max_len:]
    def as_chat(self): return [dict(role=m.role, content=m.content) for m in self.messages]
