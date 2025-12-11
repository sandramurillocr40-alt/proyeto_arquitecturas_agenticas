from core.state import PipelineState
class SummarizerAgent:
    def _ext(self,state):return '\n'.join(a.text for a in state.articles)
    def run(self,state):text=self._ext(state);state.summary=text[:800]+'...' if len(text)>800 else text;return state