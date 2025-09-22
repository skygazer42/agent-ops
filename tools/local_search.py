from .base import Tool, ToolResult
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class LocalSearch(Tool):
    name='local_search'; description='Search local text corpus in datasets/web_cache/*.txt'
    def __init__(self, base='datasets/web_cache'):
        self.base=Path(base); self.docs=[]; self.names=[]
        for fp in sorted(self.base.glob('*.txt')):
            self.docs.append(fp.read_text(encoding='utf-8',errors='ignore')); self.names.append(fp.name)
        self.v=TfidfVectorizer(max_features=5000); self.mat=self.v.fit_transform(self.docs) if self.docs else None
    def run(self, query:str, topk:int=3, **kwargs)->ToolResult:
        if not self.docs: return ToolResult('No local docs.')
        qv=self.v.transform([query]); sims=cosine_similarity(qv,self.mat)[0]; idx=sims.argsort()[::-1][:topk]
        out=[]; 
        for i in idx: out.append(f'[{self.names[i]}] '+self.docs[i][:200].replace('\n',' ') + f' ... (score={sims[i]:.3f})')
        return ToolResult('\n'.join(out), meta={'indices': list(map(int, idx))})
