from .base import Tool, ToolResult
import math, re
class Calculator(Tool):
    name='calculator'; description='Evaluate arithmetic expressions safely.'
    def run(self, query:str, **kwargs)->ToolResult:
        expr=query.strip()
        if not re.fullmatch(r'[0-9+\-*/(). \t]+', expr): return ToolResult('ERROR: unsupported characters')
        try: return ToolResult(str(eval(expr, {'__builtins__':{}}, {'sqrt':math.sqrt})))
        except Exception as e: return ToolResult(f'ERROR: {e}')
