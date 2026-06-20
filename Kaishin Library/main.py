import os
import sys
from model.telaLogin import telaLogin
from utils import resource_path

import builtins
original_open = builtins.open

def open(file, *args, **kwargs):
    """Sobrescreve open para ajustar automaticamente o caminho dos arquivos."""
    file = resource_path(file)
    return original_open(file, *args, **kwargs)

builtins.open = open

# Importações para garantir que o PyInstaller inclua os módulos
import model.cliente
import model.bibliotecario
import model.emprestimos
import model.livro
import model.usuario

if __name__ == "__main__":
    caminho_logo = resource_path("imagens", "logo.png")
    tela_login = telaLogin()
