import os
class LLMClient:
    def __init__(self): self.provider=os.getenv('LLM_PROVIDER','none'); self.model=os.getenv('OPENAI_MODEL','gpt-4o-mini')
    def complete(self, messages): 
        if self.provider=='openai':
            try:
                from openai import OpenAI
                client=OpenAI(); resp=client.chat.completions.create(model=self.model, messages=messages)
                return resp.choices[0].message.content
            except Exception as e: return f"[LLM error: {e}]"
        return "(no-llm) If math -> calculator; if info -> local_search; else finish."
