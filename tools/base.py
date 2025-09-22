from dataclasses import dataclass
from typing import Any, Dict
@dataclass
class ToolResult: content:str; meta:Dict[str,Any]|None=None
class Tool:
    name:str='tool'; description:str='generic tool'
    def run(self, query:str, **kwargs)->ToolResult: raise NotImplementedError
