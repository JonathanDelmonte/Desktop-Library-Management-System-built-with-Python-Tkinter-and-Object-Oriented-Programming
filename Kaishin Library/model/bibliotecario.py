from model.livro import Livro
from model.emprestimos import Emprestimos

class Bibliotecario:
    def __init__(self, nome):
        self.nome = nome

    # Funções relacionadas a empréstimos
    def visualizar_emprestimos(self):
        """Retorna todos os empréstimos realizados."""
        return Emprestimos.listar_emprestimos()

    def adicionar_emprestimo(self, codigo_cliente, codigo_livro):
        """Adiciona um novo empréstimo."""
        return Emprestimos.adicionar_emprestimo(codigo_cliente, codigo_livro)

    def renovar_emprestimo(self, codigo_emprestimo):
        """
        Renova um empréstimo existente.
        Regras:
        - Um empréstimo pode ser renovado até 3 vezes.
        """
        mensagem = Emprestimos.renovar_emprestimo(codigo_emprestimo)
        return mensagem

    def excluir_emprestimo(self, codigo_emprestimo):
        """Exclui um empréstimo existente."""
        Emprestimos.excluir_emprestimo(codigo_emprestimo)

