import os
from model.emprestimos import Emprestimos

PASTA_ARQUIVOS = "arquivos.txt"
ARQUIVO_LIVROS = os.path.join(PASTA_ARQUIVOS, "livros.txt")

os.makedirs(PASTA_ARQUIVOS, exist_ok=True)
if not os.path.exists(ARQUIVO_LIVROS):
    with open(ARQUIVO_LIVROS, "w", encoding="utf-8") as f:
        pass

class Livro:
    @staticmethod
    def listar_livros():
        """Retorna uma lista de dicionários com todos os livros disponíveis na biblioteca."""
        livros = []
        with open(ARQUIVO_LIVROS, "r", encoding="utf-8") as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    try:
                        codigo, nome, autor = linha.split(",", 2)
                        livros.append({"codigo": codigo, "nome": nome, "autor": autor})
                    except ValueError:
                        print(f"Linha mal formatada ignorada: {linha}")
        return livros

    @staticmethod
    def obter_livro(codigo):
        """Retorna as informações de um livro específico pelo código."""
        livros = Livro.listar_livros()
        for livro in livros:
            if livro["codigo"] == codigo:
                return livro
        return None

