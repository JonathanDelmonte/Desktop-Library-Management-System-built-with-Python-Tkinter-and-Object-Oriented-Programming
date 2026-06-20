import os
import random
from datetime import datetime, timedelta

PASTA_ARQUIVOS = "arquivos.txt"
ARQUIVO_EMPRESTIMOS = os.path.join(PASTA_ARQUIVOS, "emprestimos.txt")

os.makedirs(PASTA_ARQUIVOS, exist_ok=True)
if not os.path.exists(ARQUIVO_EMPRESTIMOS):
    with open(ARQUIVO_EMPRESTIMOS, "w", encoding="utf-8") as f:
        pass


class Emprestimos:
    @staticmethod
    def listar_emprestimos():
        """Lista todos os empréstimos realizados."""
        with open(ARQUIVO_EMPRESTIMOS, "r", encoding="utf-8") as f:
            return [linha.strip() for linha in f if linha.strip()]

    @staticmethod
    def listar_emprestimos_cliente(codigo_cliente):
        """Lista os empréstimos específicos de um cliente."""
        emprestimos = Emprestimos.listar_emprestimos()
        return [e for e in emprestimos if e.split(",")[1] == codigo_cliente]

