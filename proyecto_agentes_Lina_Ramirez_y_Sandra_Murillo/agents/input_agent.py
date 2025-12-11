from core.state import PipelineState
class InputAgent:
    def run(self, query:str, source_url:str)->PipelineState:
        state=PipelineState(query=query,source_url=source_url);
        state.metadata['input_agent']={'status':'ok'};return state