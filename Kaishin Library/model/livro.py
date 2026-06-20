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

    @staticmethod
    def adicionar_livro(codigo, nome, autor):
        """Adiciona um novo livro ao arquivo, garantindo que o código e o nome sejam únicos."""
        livros = Livro.listar_livros()
        for livro in livros:
            if livro["codigo"] == codigo:
                raise ValueError(f"Já existe um livro com o código '{codigo}'.")
            if livro["nome"].lower() == nome.lower():
                raise ValueError(f"Já existe um livro com o nome '{nome}'.")
        with open(ARQUIVO_LIVROS, "a", encoding="utf-8") as f:
            f.write(f"{codigo},{nome},{autor}\n")

    @staticmethod
    @staticmethod
    def editar_livro(codigo_atual, novo_codigo=None, novo_nome=None, novo_autor=None):
        """Edita as informações de um livro, incluindo o código."""
        livros = Livro.listar_livros()
        encontrado = False
        codigos_existentes = {livro["codigo"] for livro in livros if livro["codigo"] != codigo_atual}
        nomes_existentes = {livro["nome"].lower() for livro in livros if livro["codigo"] != codigo_atual}
        with open(ARQUIVO_LIVROS, "w", encoding="utf-8") as f:
            for livro in livros:
                if livro["codigo"] == codigo_atual:
                    encontrado = True
                    if novo_codigo:
                        if novo_codigo in codigos_existentes:
                            raise ValueError(f"Já existe um livro com o código '{novo_codigo}'.")
                        else:
                            Emprestimos.atualizar_codigo_livro(codigo_atual, novo_codigo)
                            livro["codigo"] = novo_codigo
                    if novo_nome:
                        if novo_nome.lower() in nomes_existentes:
                            raise ValueError(f"Já existe um livro com o nome '{novo_nome}'.")
                        livro["nome"] = novo_nome
                    if novo_autor:
                        livro["autor"] = novo_autor
                f.write(f"{livro['codigo']},{livro['nome']},{livro['autor']}\n")
        if not encontrado:
            raise ValueError(f"Nenhum livro encontrado com o código '{codigo_atual}'.")

    @staticmethod
    def remover_livro(codigo):
        """Remove um livro pelo código."""
        livros = Livro.listar_livros()
        livros_filtrados = [livro for livro in livros if livro["codigo"] != codigo]
        if len(livros) == len(livros_filtrados):
            raise ValueError(f"Nenhum livro encontrado com o código '{codigo}'.")
        with open(ARQUIVO_LIVROS, "w", encoding="utf-8") as f:
            for livro in livros_filtrados:
                f.write(f"{livro['codigo']},{livro['nome']},{livro['autor']}\n")

