from agents import InputAgent
from core.state import PipelineState
def run_input_stage(query,url)->PipelineState:
    return InputAgent().run(query, url)