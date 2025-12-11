from pipeline import *
URL='https://www.eltiempo.com/politica'
consulta='Analizar noticias recientes'
state=run_input_stage(consulta,URL)
state=run_web_stage(state)
state=run_summarizer_stage(state)
state=run_analytics_stage(state)
state=run_memory_stage(state)
run_output_stage(state)