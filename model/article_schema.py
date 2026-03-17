from pydantic import BaseModel, Field
from typing import List, Optional

class ArticleStructure(BaseModel):
    """Esquema para o Agente 1 (Seções do Artigo)"""
    title: str
    abstract: str
    introduction: str
    method: str
    discussion: str
    results: str

class GraphEntities(BaseModel):
    """Esquema para o Agente 2 (Nós do Grafo)"""
    authors: List[str]
    year: int
    source: Optional[str] = Field(None, description="Fonte ou periódico de publicação")
    frameworks: List[str]
    countries: List[str]
    game_theory_approaches: List[str]
    heterogenic_clients: List[str]

class FullArticleAnalysis(BaseModel):
    article: ArticleStructure
    entities: GraphEntities