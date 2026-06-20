from utils import resource_path
from tkinter import *
from tkinter import ttk, messagebox, simpledialog
from model.bibliotecario import Bibliotecario
from model.cliente import Cliente
from datetime import datetime
from tkinter import PhotoImage, Label
from PIL import Image, ImageTk
import os

class TelaPrincipal(Frame):
    def __init__(self, parent, tipo_usuario, nome_usuario, senha_usuario, gmail_usuario):
        super().__init__(parent)
        self.parent = parent
        self.tipo_usuario = tipo_usuario
        self.nome_usuario = nome_usuario
        self.senha_usuario = senha_usuario
        self.gmail_usuario = gmail_usuario

        if tipo_usuario == "Bibliotecario":
            self.usuario = Bibliotecario(nome_usuario)
        elif tipo_usuario == "Cliente":
            self.usuario = Cliente(nome_usuario)
        else:
            messagebox.showerror("Erro", f"Tipo de usuário desconhecido: {tipo_usuario}")
            parent.destroy()
            return

        # Definição das cores
        self.cor_fundo = '#f0f0f0'
        self.cor_secundaria = '#ffffff'
        self.cor_botoes = '#d9d9d9'
        self.cor_borda = '#000000'
        self.cor_contorno = '#6a9c2d'

        # Configuração do estilo
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure('TLabel', font=('Helvetica', 12))
        self.style.configure('TButton', font=('Helvetica', 12))
        self.style.configure('TNotebook.Tab', font=('Helvetica', 18, 'bold'))
        self.style.configure('Header.TLabel', font=('Helvetica', 20, 'bold'))

        self.style.configure('Green.TButton',
                             borderwidth=1,
                             relief='solid',
                             foreground=self.cor_contorno,
                             background=self.cor_fundo,
                             font=('Helvetica', 12, 'bold'))
        self.style.map('Green.TButton',
                       foreground=[('active', self.cor_contorno)],
                       background=[('active', '#e6ffe6')])

        self.centralizar_janela(1200, 800)
        self.parent.title("Kaishin Library")
        self.pack(fill='both', expand=True)

        # Cabeçalho com nome e logo
        self.criar_cabecalho()

        # Frame Externo com Contorno Verde
        self.frame_externo = Frame(self, bg=self.cor_contorno, bd=2, relief='solid')
        self.frame_externo.pack(fill='both', expand=True, padx=10, pady=10)

        self.notebook = ttk.Notebook(self.frame_externo)
        self.notebook.pack(fill='both', expand=True)

        # Seção Livros
        self.frame_livros = Frame(self.notebook, bg=self.cor_fundo)
        self.notebook.add(self.frame_livros, text="Livros")

        # Seção Empréstimos
        self.frame_emprestimos = Frame(self.notebook, bg=self.cor_fundo)
        self.notebook.add(self.frame_emprestimos, text="Empréstimos")

        # Seção Sobre Nós
        self.frame_sobre = Frame(self.notebook, bg=self.cor_fundo)
        self.notebook.add(self.frame_sobre, text="Sobre Nós")

        # Seção Perfil
        self.frame_perfil = Frame(self.notebook, bg=self.cor_fundo)
        self.notebook.add(self.frame_perfil, text="Perfil")

        self.criar_secao_livros()
        self.criar_secao_emprestimos()
        self.criar_secao_sobre()
        self.criar_secao_perfil()

    def centralizar_janela(self, largura, altura):
        """Centraliza a janela principal na tela"""
        self.parent.geometry(f"{largura}x{altura}")
        self.parent.update_idletasks()
        width = self.parent.winfo_width()
        height = self.parent.winfo_height()
        x = (self.parent.winfo_screenwidth() // 2) - (width // 2)
        y = (self.parent.winfo_screenheight() // 2) - (height // 2)
        self.parent.geometry(f'{width}x{height}+{x}+{y}')

    def criar_cabecalho(self):
        """Cria o cabeçalho com o nome e logo da empresa, alinhados ao lado direito inferior"""
        cabecalho = Frame(self.parent, bg=self.cor_fundo)
        cabecalho.pack(fill='x')

        cabecalho_direito = Frame(cabecalho, bg=self.cor_fundo)
        cabecalho_direito.pack(side=RIGHT, anchor='s', padx=10, pady=10)

        try:
            caminho_logo = resource_path("imagens", "logo.png")
            image = Image.open(caminho_logo)

            desired_height = 50
            aspect_ratio = image.width / image.height
            new_width = int(desired_height * aspect_ratio)
            image = image.resize((new_width, desired_height), Image.LANCZOS)

            self.logo_image = ImageTk.PhotoImage(image)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao carregar a logo: {e}")
            self.logo_image = None

        if self.logo_image:
            label_logo = Label(cabecalho_direito, image=self.logo_image, bg=self.cor_fundo)
            label_logo.pack(side=LEFT, padx=5, pady=5)
        else:
            label_logo = None

        label_nome_empresa = Label(cabecalho_direito, text="Kaishin Library", font=('Helvetica', 24, 'bold'),
                                   bg=self.cor_fundo, fg=self.cor_borda)
        label_nome_empresa.pack(side=LEFT, padx=10, pady=5)

