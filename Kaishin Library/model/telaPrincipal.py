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

    def criar_secao_livros(self):
        """Cria a seção de Livros"""
        label_livros = ttk.Label(self.frame_livros, text=f"Bem-vindo, {self.nome_usuario}!", style='Header.TLabel')
        label_livros.pack(pady=10)

        search_frame = Frame(self.frame_livros, bg=self.cor_fundo)
        search_frame.pack(pady=10)

        self.search_var = StringVar()
        entry_search = ttk.Entry(search_frame, textvariable=self.search_var, font=('Helvetica', 12), width=30)
        entry_search.pack(side=LEFT, padx=5)
        entry_search.bind('<Return>', lambda event: self.atualizar_lista_livros())

        btn_search = ttk.Button(search_frame, text="Pesquisar", command=self.atualizar_lista_livros, style='Green.TButton')
        btn_search.pack(side=LEFT, padx=5)

        if self.tipo_usuario == "Bibliotecario":
            btn_add = ttk.Button(search_frame, text="Adicionar Livro", command=self.adicionar_livro, style='Green.TButton')
            btn_add.pack(side=LEFT, padx=5)

        container = Frame(self.frame_livros, bg=self.cor_fundo)
        container.pack(fill='both', expand=True)

        self.canvas_livros = Canvas(container, bg=self.cor_fundo, highlightthickness=0)
        self.scrollbar_livros = ttk.Scrollbar(container, orient=VERTICAL, command=self.canvas_livros.yview)
        self.canvas_livros.configure(yscrollcommand=self.scrollbar_livros.set)

        self.lista_livros_frame = Frame(self.canvas_livros, bg=self.cor_fundo)

        self.canvas_livros_window = self.canvas_livros.create_window((0, 0), window=self.lista_livros_frame, anchor='nw')

        self.canvas_livros.pack(side=LEFT, fill='both', expand=True)
        self.scrollbar_livros.pack(side=RIGHT, fill='y')

        self.lista_livros_frame.bind("<Configure>", lambda event: self.canvas_livros.configure(
            scrollregion=self.canvas_livros.bbox("all")))

        self.canvas_livros.bind("<Configure>", self._on_canvas_livros_configure)

        self.canvas_livros.bind("<Enter>", self._bound_to_mousewheel_livros)
        self.canvas_livros.bind("<Leave>", self._unbound_to_mousewheel_livros)

        self.atualizar_lista_livros()

    def _on_canvas_livros_configure(self, event):
        """Ajusta a largura do Frame interno para coincidir com a largura do Canvas"""
        canvas_width = event.width
        self.canvas_livros.itemconfig(self.canvas_livros_window, width=canvas_width)

    def _bound_to_mousewheel_livros(self, event):
        self.canvas_livros.bind_all("<MouseWheel>", self._on_mousewheel_livros)

    def _unbound_to_mousewheel_livros(self, event):
        self.canvas_livros.unbind_all("<MouseWheel>")

    def _on_mousewheel_livros(self, event):
        self.canvas_livros.yview_scroll(int(-1*(event.delta/120)), "units")

    def atualizar_lista_livros(self):
        """Atualiza a lista de livros exibida"""
        for widget in self.lista_livros_frame.winfo_children():
            widget.destroy()

        livros = self.usuario.visualizar_livros()
        print(f"Livros retornados: {livros}")
        filtro = self.search_var.get().lower()

        livros_filtrados = [livro for livro in livros if filtro in livro['nome'].lower() or filtro in livro['autor'].lower()]
        print(f"Livros filtrados: {livros_filtrados}")

        if not livros_filtrados:
            label_no_results = ttk.Label(
                self.lista_livros_frame,
                text="Nenhum livro encontrado.",
                font=('Helvetica', 14),
                anchor='center'
            )
            label_no_results.pack(pady=20, fill='x', expand=True)
            return

        for idx, livro in enumerate(livros_filtrados):
            frame_livro = Frame(self.lista_livros_frame, bg=self.cor_secundaria, bd=1, relief='solid')
            frame_livro.pack(fill='x', padx=10, pady=5)

            titulo_formatado = (livro['nome'][:497] + '...') if len(livro['nome']) > 500 else livro['nome']
            autor_formatado = (livro['autor'][:97] + '...') if len(livro['autor']) > 100 else livro['autor']

            label_info = ttk.Label(
                frame_livro,
                text=f"{livro['codigo']} - {titulo_formatado} por {autor_formatado}",
                font=('Helvetica', 12),
                wraplength=800,
                justify=LEFT
            )
            label_info.pack(side=LEFT, padx=10, pady=5, fill='x', expand=True)

            btn_visualizar = ttk.Button(frame_livro, text="Visualizar Livro",
                                        command=lambda l=livro: self.visualizar_livro(l), style='Green.TButton')
            btn_visualizar.pack(side=RIGHT, padx=10, pady=5)

