import spacy
from nltk.sentiment import SentimentIntensityAnalyzer
from core.state import PipelineState
class TextAnalyticsAgent:
    def __init__(self,model='es_core_news_md'):
        self.nlp=spacy.load(model);self.sia=SentimentIntensityAnalyzer()
    def run(self,state):doc=self.nlp(state.summary);state.ner_entities=[{'text':e.text,'label':e.label_} for e in doc.ents];state.sentiment=self.sia.polarity_scores(state.summary);return state