import os
from dotenv import load_dotenv
from utils.pdf_processor import PDFProcessor
from agents.llm_call import LLMCallAgent
from database_manager import Neo4jManager

load_dotenv()

def main(pdf_path):
    print(f"--- Iniciando processamento: {pdf_path} ---")
    db = Neo4jManager()

    llm_agent = LLMCallAgent()

    try:
        raw_text = PDFProcessor.extract_text(pdf_path)
        print("Texto extraído com sucesso.")

        extracted_text = llm_agent.process_article(raw_text)
        structured_article = extracted_text.article
        entities = extracted_text.entities

        print(f"---------------Entidades identificadas---------------")
        print(f"Autores: {entities.authors}")
        print(f"Metodologias: {structured_article.method}")
        print(f"Frameworks: {entities.frameworks}")
        print(f"Países: {entities.countries}")
        print(f"Abordagens de Teoria dos Jogos: {entities.game_theory_approaches}")
        print(f"Clientes Heterogêneos: {entities.heterogenic_clients}")

        db.save_article_and_graph(structured_article, entities)
        print("--- Dados salvos no Neo4j! ---")

    except FileNotFoundError as e:
        print(f"Arquivo PDF não encontrado: {pdf_path}")
        print(f"Erro: {e}")
    except RuntimeError as e:
        print(f"Erro ao processar o PDF: {e}")
    except Exception as e:
        print(f"Erro no pipeline: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    arquivo_teste = "articles/seu_artigo_exemplo.pdf"
    if os.path.exists(arquivo_teste):
        main(arquivo_teste)
    else:
        print("Aguardando arquivo PDF na pasta articles/ para iniciar.")