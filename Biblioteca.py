import csv
import os
import tkinter as tk
from tkinter import messagebox

# Cada livro é um dicionário com as chaves: titulo, autor, ano, isbn, status.
# "status" é sempre "disponível" ou "emprestado". Guardamos tudo em UMA
ARQUIVO_LIVROS = "livros.csv"
CAMPOS_CSV = ["titulo", "autor", "ano", "isbn", "status"]

# FUNÇÕES DE PERSISTÊNCIA (leitura/escrita em arquivo)

def carregar_livros(caminho_arquivo):
    """Lê o catálogo salvo em um arquivo CSV e devolve uma lista de
    dicionários. Se o arquivo ainda não existir (primeira execução do
    programa), devolve uma lista vazia em vez de dar erro."""
    livros = []
    if os.path.exists(caminho_arquivo):
        with open(caminho_arquivo, mode="r", encoding="utf-8", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                livros.append({
                    "titulo": linha["titulo"],
                    "autor": linha["autor"],
                    "ano": linha["ano"],
                    "isbn": linha["isbn"],
                    "status": linha["status"],
                })
    return livros


def salvar_livros(lista_livros, caminho_arquivo):
    """Sobrescreve o arquivo CSV com o conteúdo atual da lista de livros.
    Retorna True se salvou com sucesso e False se algum erro de escrita
    aconteceu (ex.: sem permissão de escrita na pasta)."""
    try:
        with open(caminho_arquivo, mode="w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_CSV)
            escritor.writeheader()
            for livro in lista_livros:
                escritor.writerow(livro)
        return True
    except OSError:
        return False

# FUNÇÕES DE REGRA DE NEGÓCIO
# (recebem a lista de livros e os dados necessários como parâmetro,
#  e retornam um resultado - não dependem apenas de variáveis globais)

def cadastrar_livro(lista_livros, titulo, autor, ano, isbn):
    """Cria um novo livro com status inicial 'disponível' e o adiciona
    à lista recebida. Retorna o dicionário criado em caso de sucesso,
    ou None se algum campo obrigatório estiver vazio ou o ano não for
    um número válido."""
    titulo, autor, ano, isbn = titulo.strip(), autor.strip(), ano.strip(), isbn.strip()

    if not titulo or not autor or not ano or not isbn:
        return None
    if not ano.isdigit():
        return None

    novo_livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "isbn": isbn,
        "status": "disponível",
    }
    lista_livros.append(novo_livro)
    return novo_livro


def buscar_livro(lista_livros, termo):
    """Procura livros cujo título OU autor contenha o termo pesquisado
    (comparação sem diferenciar maiúsculas/minúsculas). Retorna uma
    lista com todos os livros encontrados (pode ser uma lista vazia)."""
    termo = termo.strip().lower()
    return [
        livro for livro in lista_livros
        if termo in livro["titulo"].lower() or termo in livro["autor"].lower()
    ]


def registrar_emprestimo(lista_livros, titulo):
    """Procura o livro pelo título exato e, se ele estiver disponível,
    muda seu status para 'emprestado'. Retorna o dicionário do livro
    alterado em caso de sucesso, ou None se o livro não existir ou já
    estiver emprestado."""
    for livro in lista_livros:
        if livro["titulo"].strip().lower() == titulo.strip().lower():
            if livro["status"] == "disponível":
                livro["status"] = "emprestado"
                return livro
            return None  # já estava emprestado
    return None  # não encontrado


def registrar_devolucao(lista_livros, titulo):
    """Procura o livro pelo título exato e, se ele estiver emprestado,
    muda seu status de volta para 'disponível'. Retorna o dicionário
    do livro alterado em caso de sucesso, ou None se o livro não
    existir ou não estiver emprestado."""
    for livro in lista_livros:
        if livro["titulo"].strip().lower() == titulo.strip().lower():
            if livro["status"] == "emprestado":
                livro["status"] = "disponível"
                return livro
            return None
    return None


def ordenar_livros(lista_livros, criterio):
    """Retorna uma NOVA lista com os livros ordenados por 'titulo',
    'autor' ou 'ano' (a lista original não é modificada). Se o
    critério informado for inválido, ordena por título por padrão."""
    if criterio not in ("titulo", "autor", "ano"):
        criterio = "titulo"
 
    if criterio == "ano":
        # o ano é guardado como texto no dicionário; convertemos para
        # número apenas na hora de comparar, sem alterar o dado original
        return sorted(lista_livros, key=lambda l: int(l["ano"]) if l["ano"].isdigit() else 0)
 
    return sorted(lista_livros, key=lambda l: l[criterio].lower())

def isbn_ja_cadastrado(lista_livros, isbn):
    """Verifica se já existe algum livro no acervo com o mesmo ISBN.
    Retorna True se o ISBN já estiver em uso, False caso contrário."""
    isbn = isbn.strip()
    return any(livro["isbn"] == isbn for livro in lista_livros)
 
 
def contar_livros(lista_livros):
    """Conta quantos livros existem ao todo, quantos estão disponíveis
    e quantos estão emprestados. Retorna uma tupla
    (total, disponiveis, emprestados)."""
    total = len(lista_livros)
    disponiveis = sum(1 for livro in lista_livros if livro["status"] == "disponível")
    emprestados = total - disponiveis
    return total, disponiveis, emprestados


# ESTADO GLOBAL DA APLICAÇÃO
Livros = carregar_livros(ARQUIVO_LIVROS)  # catálogo carregado do arquivo ao abrir o programa

# FUNÇÕES DE INTERFACE (conectam os botões às funções de negócio acima)

def exibir_janela_resultados(lista, titulo_janela):
    """Abre uma janela secundária mostrando uma lista de livros
    formatada, usada tanto para 'Listar', 'Buscar' quanto 'Ordenar'."""
    janela_lista = tk.Toplevel(janela)
    janela_lista.title(titulo_janela)
    janela_lista.geometry("460x420")

    tk.Label(janela_lista, text=titulo_janela, font=("Arial", 14, "bold")).pack(pady=10)

    if not lista:
        tk.Label(janela_lista, text="Nenhum livro encontrado.").pack()
    else:
        for livro in lista:
            texto = f"{livro['titulo']} — {livro['autor']} ({livro['ano']}) — {livro['status'].capitalize()}"
            tk.Label(janela_lista, text=texto, anchor="w", justify="left", wraplength=420).pack(fill="x", padx=10, pady=2)


def ao_cadastrar():
    """Handler do botão Cadastrar: lê os campos do formulário, tenta
    cadastrar o livro e dá feedback visual ao usuário."""
    livro = cadastrar_livro(
        Livros,
        entrada_titulo.get(),
        entrada_autor.get(),
        entrada_ano.get(),
        entrada_isbn.get(),
    )

    if livro is None:
        messagebox.showerror(
            "Erro ao cadastrar",
            "Preencha todos os campos. O ano de publicação precisa ser um número."
        )
        return

    salvar_livros(Livros, ARQUIVO_LIVROS)
    messagebox.showinfo("Sucesso", f"Livro '{livro['titulo']}' cadastrado com sucesso!")

    for campo in (entrada_titulo, entrada_autor, entrada_ano, entrada_isbn):
        campo.delete(0, tk.END)


def ao_emprestar():
    """Handler do botão Emprestar: registra o empréstimo do livro
    informado, se ele estiver disponível."""
    titulo = entrada_registrar.get()
    livro = registrar_emprestimo(Livros, titulo)

    if livro:
        salvar_livros(Livros, ARQUIVO_LIVROS)
        messagebox.showinfo("Empréstimo registrado", f"'{livro['titulo']}' agora está emprestado.")
        entrada_registrar.delete(0, tk.END)
    else:
        messagebox.showerror("Erro", "Livro não encontrado ou já está emprestado.")


def ao_devolver():
    """Handler do botão Devolver: registra a devolução do livro
    informado, se ele estiver emprestado."""
    titulo = entrada_devolver.get()
    livro = registrar_devolucao(Livros, titulo)

    if livro:
        salvar_livros(Livros, ARQUIVO_LIVROS)
        messagebox.showinfo("Devolução registrada", f"'{livro['titulo']}' está disponível novamente.")
        entrada_devolver.delete(0, tk.END)
    else:
        messagebox.showerror("Erro", "Livro não encontrado ou não está emprestado.")


def ao_buscar():
    """Handler do botão Buscar: procura por título ou autor e mostra
    os resultados em uma janela separada."""
    termo = entrada_buscar.get()
    resultados = buscar_livro(Livros, termo)
    exibir_janela_resultados(resultados, f"Resultados da busca por '{termo}'")


def ao_listar():
    """Handler do botão Listar: mostra todos os livros cadastrados."""
    exibir_janela_resultados(Livros, "Lista de Livros")


def ao_ordenar():
    """Handler do botão Ordenar: ordena o catálogo pelo critério
    escolhido no menu suspenso (título, autor ou ano)."""
    criterio = variavel_criterio.get()
    lista_ordenada = ordenar_livros(Livros, criterio)
    exibir_janela_resultados(lista_ordenada, f"Livros ordenados por {criterio}")


def ao_fechar():
    """Garante que o catálogo seja salvo em arquivo antes de fechar
    a janela principal, mesmo que o usuário feche pelo X."""
    salvar_livros(Livros, ARQUIVO_LIVROS)
    janela.destroy()

def atualizar_contador():
    """Atualiza o texto do rodapé com o total de livros e quantos
    estão disponíveis/emprestados no momento. Chamada sempre que o
    acervo muda (cadastro, empréstimo, devolução)."""
    total, disponiveis, emprestados = contar_livros(Livros)
    label_contador.config(
        text=f"{total} livro(s) no total   •   {disponiveis} disponível(is)   •   {emprestados} emprestado(s)"
    )

COR_FUNDO = "#EAF2F8"        # fundo geral das janelas
COR_FUNDO_CARTAO = "#FFFFFF"  # fundo dos campos de entrada
COR_TITULO = "#154360"       # azul bem escuro, usado no título
COR_TEXTO = "#1B2631"        # cor do texto dos labels
COR_BORDA_ENTRADA = "#AED6F1"  # azul claro, borda dos campos
COR_BOTAO = "#2E86C1"        # azul principal dos botões de ação
COR_BOTAO_HOVER = "#21618C"  # azul mais escuro ao clicar
COR_BOTAO_TEXTO = "#FFFFFF"
COR_SAIR = "#5D6D7E"         # cinza-azulado para o botão Sair (ação diferente)
COR_SAIR_HOVER = "#48545F"
 
FONTE_LABEL = ("Arial", 10)
FONTE_BOTAO = ("Arial", 10, "bold")


def criar_label(pai, texto, **kwargs):
    """Cria um Label já com o estilo padrão do sistema (evita repetir
    as mesmas opções de cor/fonte em cada Label criado)."""
    return tk.Label(pai, text=texto, bg=COR_FUNDO, fg=COR_TEXTO, font=FONTE_LABEL, **kwargs)
 
 
def criar_entrada(pai, **kwargs):
    """Cria um Entry já com o estilo padrão do sistema."""
    return tk.Entry(
        pai, bg=COR_FUNDO_CARTAO, fg=COR_TEXTO,
        relief="flat", highlightthickness=1,
        highlightbackground=COR_BORDA_ENTRADA, highlightcolor=COR_BOTAO,
        **kwargs
    )
 
 
def criar_botao(pai, texto, comando, cor=COR_BOTAO, cor_hover=COR_BOTAO_HOVER, **kwargs):
    """Cria um Button já com o estilo padrão do sistema (cor azul por
    padrão; o botão Sair usa uma cor diferente para se destacar)."""
    return tk.Button(
        pai, text=texto, command=comando, font=FONTE_BOTAO,
        bg=cor, fg=COR_BOTAO_TEXTO, activebackground=cor_hover,
        activeforeground=COR_BOTAO_TEXTO, relief="flat",
        cursor="hand2", padx=8, pady=4, **kwargs
    )


# MONTAGEM DA INTERFACE GRÁFICA

janela = tk.Tk()
janela.title("Conheciteca")
janela.geometry("820x500")
janela.configure(bg=COR_FUNDO)
janela.grid_columnconfigure(0, weight=1)
janela.grid_columnconfigure(1, weight=1)
janela.protocol("WM_DELETE_WINDOW", ao_fechar)  # salva o arquivo ao clicar no X
 
titulo = tk.Label(janela, text="Conheciteca", font=("Arial", 20, "bold"), bg=COR_FUNDO, fg=COR_TITULO)
titulo.grid(row=0, column=0, columnspan=3, pady=10)
 
# --- Cadastro de livro ---
label_titulo = criar_label(janela, "Título do Livro:")
label_titulo.grid(row=1, column=0, sticky="e")
entrada_titulo = criar_entrada(janela)
entrada_titulo.grid(row=1, column=1)
 
label_autor = criar_label(janela, "Autor:")
label_autor.grid(row=2, column=0, sticky="e")
entrada_autor = criar_entrada(janela)
entrada_autor.grid(row=2, column=1)
 
label_ano = criar_label(janela, "Ano de Publicação:")
label_ano.grid(row=3, column=0, sticky="e")
entrada_ano = criar_entrada(janela)
entrada_ano.grid(row=3, column=1)
 
label_isbn = criar_label(janela, "Código ISBN:")
label_isbn.grid(row=4, column=0, sticky="e")
entrada_isbn = criar_entrada(janela)
entrada_isbn.grid(row=4, column=1)
 
botao_cadastrar = criar_botao(janela, "Cadastrar", ao_cadastrar, width=14)
botao_cadastrar.grid(row=1, column=2, rowspan=4, padx=10)
 
# --- Empréstimo ---
label_registrar = criar_label(janela, "Registrar empréstimo (título):")
label_registrar.grid(row=5, column=0, sticky="e")
entrada_registrar = criar_entrada(janela)
entrada_registrar.grid(row=5, column=1)
botao_emprestar = criar_botao(janela, "Emprestar", ao_emprestar, width=14)
botao_emprestar.grid(row=5, column=2)
 
# --- Devolução ---
label_devolver = criar_label(janela, "Registrar devolução (título):")
label_devolver.grid(row=6, column=0, sticky="e")
entrada_devolver = criar_entrada(janela)
entrada_devolver.grid(row=6, column=1)
botao_devolver = criar_botao(janela, "Devolver", ao_devolver, width=14)
botao_devolver.grid(row=6, column=2)
 
# --- Busca (por título ou autor) ---
label_buscar = criar_label(janela, "Buscar (título ou autor):")
label_buscar.grid(row=7, column=0, sticky="e")
entrada_buscar = criar_entrada(janela)
entrada_buscar.grid(row=7, column=1)
botao_buscar = criar_botao(janela, "Buscar", ao_buscar, width=14)
botao_buscar.grid(row=7, column=2)
 
# --- Ordenação ---
label_ordenar = criar_label(janela, "Ordenar por:")
label_ordenar.grid(row=8, column=0, sticky="e")
variavel_criterio = tk.StringVar(value="titulo")
menu_criterio = tk.OptionMenu(janela, variavel_criterio, "titulo", "autor", "ano")
menu_criterio.configure(
    bg=COR_FUNDO_CARTAO, fg=COR_TEXTO, activebackground=COR_BORDA_ENTRADA,
    highlightthickness=1, highlightbackground=COR_BORDA_ENTRADA, relief="flat"
)
menu_criterio["menu"].configure(bg=COR_FUNDO_CARTAO, fg=COR_TEXTO)
menu_criterio.grid(row=8, column=1, sticky="w")
botao_ordenar = criar_botao(janela, "Ordenar", ao_ordenar, width=14)
botao_ordenar.grid(row=8, column=2)
 
# --- Ações gerais ---
botao_listar = criar_botao(janela, "Listar Todos", ao_listar, width=14)
botao_listar.grid(row=9, column=0, pady=15)
 
botao_sair = criar_botao(janela, "Sair", ao_fechar, cor=COR_SAIR, cor_hover=COR_SAIR_HOVER, width=14)
botao_sair.grid(row=9, column=2, pady=15)

# --- Rodapé com estatísticas do acervo ---
label_contador = tk.Label(janela, text="", bg=COR_FUNDO, fg=COR_TITULO, font=("Arial", 10, "bold"))
label_contador.grid(row=10, column=0, columnspan=3, pady=(0, 10))
atualizar_contador()  # preenche o rodapé com os dados carregados do arquivo
 
# --- Atalhos de teclado: pressionar Enter equivale a clicar no botão ---
for campo_cadastro in (entrada_titulo, entrada_autor, entrada_ano, entrada_isbn):
    campo_cadastro.bind("<Return>", lambda evento: ao_cadastrar())
entrada_registrar.bind("<Return>", lambda evento: ao_emprestar())
entrada_devolver.bind("<Return>", lambda evento: ao_devolver())
entrada_buscar.bind("<Return>", lambda evento: ao_buscar())

 
janela.mainloop()