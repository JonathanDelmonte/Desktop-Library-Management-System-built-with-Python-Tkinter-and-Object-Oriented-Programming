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

    @staticmethod
    def adicionar_emprestimo(codigo_cliente, codigo_livro):
        """Adiciona um novo empréstimo."""
        codigo_emprestimo = Emprestimos.gerar_codigo_emprestimo()
        dias_emprestimo = random.randint(10, 15)
        data_emprestimo = datetime.now()
        data_devolucao = data_emprestimo + timedelta(days=dias_emprestimo)
        renovacoes = 0
        with open(ARQUIVO_EMPRESTIMOS, "a", encoding="utf-8") as f:
            linha = f"{codigo_emprestimo},{codigo_cliente},{codigo_livro},{data_emprestimo.strftime('%Y-%m-%d %H:%M:%S')},{data_devolucao.strftime('%Y-%m-%d %H:%M:%S')},{renovacoes}\n"
            f.write(linha)
        return codigo_emprestimo

    @staticmethod
    def renovar_emprestimo(codigo_emprestimo):
        """
        Renova um empréstimo existente.
        Regras:
        - Um empréstimo pode ser renovado até 3 vezes.
        """
        emprestimos = Emprestimos.listar_emprestimos()
        emprestimo_encontrado = False
        emprestimos_atualizados = []

        for emprestimo in emprestimos:
            campos = emprestimo.strip().split(",")
            if campos[0] == codigo_emprestimo:
                emprestimo_encontrado = True
                if len(campos) >= 6:
                    renovacoes = int(campos[5])
                else:
                    renovacoes = 0

                if renovacoes >= 3:
                    return "O empréstimo já foi renovado 3 vezes e não pode ser renovado novamente."

                data_devolucao_atual = datetime.strptime(campos[4], "%Y-%m-%d %H:%M:%S")
                nova_data_devolucao = data_devolucao_atual + timedelta(days=10)
                campos[4] = nova_data_devolucao.strftime("%Y-%m-%d %H:%M:%S")
                campos[5] = str(renovacoes + 1)
                emprestimo_atualizado = ",".join(campos)
                emprestimos_atualizados.append(emprestimo_atualizado)
            else:
                emprestimos_atualizados.append(emprestimo)

        if not emprestimo_encontrado:
            return "Empréstimo não encontrado."

        with open(ARQUIVO_EMPRESTIMOS, "w", encoding="utf-8") as f:
            for emprestimo in emprestimos_atualizados:
                f.write(emprestimo + "\n")

        return "Empréstimo renovado com sucesso!"

