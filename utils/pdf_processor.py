import fitz  # PyMuPDF

class PDFProcessor:
    @staticmethod
    def extract_text(pdf_path: str) -> str:
        """Extrai todo o texto de um arquivo PDF."""
        text = ""
        try:
            with fitz.open(pdf_path) as doc:
                for page in doc:
                    text += str(page.get_text())
            return text
        except Exception as e:
            raise Exception(f"Erro ao ler o PDF: {e}")

