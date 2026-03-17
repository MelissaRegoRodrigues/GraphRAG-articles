from typing import cast
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from model.article_schema import ArticleStructure, GraphEntities, FullArticleAnalysis

class LLMCallAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        self.structured_llm = self.llm.with_structured_output(FullArticleAnalysis)

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """Você é um especialista em Ontologia e Grafos de Conhecimento.
            Sua tarefa é extrair entidades específicas de um artigo científico estruturado.
            
            Extraia:
            - autores (authors)
            - source ou periódico de publicação (source)
            - ano (year)
            - frameworks (frameworks)
            - países (countries)
            - abordagens de teoria dos jogos (game_theory_approaches)
            - tipos de clientes heterogêneos citados (heterogenic_clients)
            - titulo (title)
            - abstrato (abstract)
            - introdução (introduction)
            - metodologia (method)
            - discussão (discussion)
            - resultados (results)
            
            Se não encontrar algo, retorne uma lista vazia. Não invente dados."""),
            ("human", "{text}")
        ])
        
        self.chain = self.prompt | self.structured_llm

    def process_article(self, raw_text: str) -> FullArticleAnalysis:
        """Transforma texto bruto em um objeto estruturado."""
        response = self.chain.invoke({"text": raw_text})
        return cast(FullArticleAnalysis, response)
