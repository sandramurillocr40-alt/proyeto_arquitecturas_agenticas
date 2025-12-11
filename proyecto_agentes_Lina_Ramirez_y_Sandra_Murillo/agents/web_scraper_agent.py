import requests
from bs4 import BeautifulSoup
from core.state import PipelineState,Article
class WebScraperAgent:
    def __init__(self,base_url=None,max_articles=10):self.base_url=base_url;self.max_articles=max_articles
    def _get(self,state):return state.source_url or self.base_url
    def run(self,state):url=self._get(state);s=BeautifulSoup(requests.get(url).text,'html.parser');arts=[];c=0
        
        for tag in s.find_all(['h2','h3']):
            if c>=self.max_articles:break
            t=tag.get_text(strip=True);
            if not t:continue
            link=tag.find('a');u=link['href'] if link and link.has_attr('href') else url
            arts.append(Article(title=t,url=u,text=t));c+=1
        state.articles=arts;return state