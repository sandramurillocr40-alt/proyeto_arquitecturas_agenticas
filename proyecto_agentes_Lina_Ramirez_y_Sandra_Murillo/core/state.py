from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

@dataclass
class Article:
    title: str
    url: str
    text: str

@dataclass
class PipelineState:
    query: str
    source_url: Optional[str] = None
    articles: List[Article] = field(default_factory=list)
    cleaned_text: Optional[str] = None
    summary: Optional[str] = None
    ner_entities: List[Dict[str, Any]] = field(default_factory=list)
    sentiment: List[Dict[str, Any]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
