from .calculator import Calculator
from .local_search import LocalSearch
REGISTRY={'calculator': Calculator(), 'local_search': LocalSearch()}
def get_tool(name:str): return REGISTRY[name]
