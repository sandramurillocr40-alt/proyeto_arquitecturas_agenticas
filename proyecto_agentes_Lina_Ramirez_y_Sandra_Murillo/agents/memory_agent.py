import json,datetime,os
from core.state import PipelineState
class MemoryAgent:
    def __init__(self,dir='data'):self.dir=dir;os.makedirs(dir,exist_ok=True)
    def run(self,state):fn=f"{self.dir}/res_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json";open(fn,'w',encoding='utf-8').write(json.dumps({'query':state.query,'summary':state.summary},ensure_ascii=False,indent=2));return state