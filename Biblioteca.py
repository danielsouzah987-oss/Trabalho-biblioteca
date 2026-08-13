Livros = []
Emprestados = []

def funcao_cadastrar():
    titulo = entrada_titulo.get()
    autor = entrada_autor.get()
    ano = entrada_ano.get()
    isbn = entrada_isbn.get()

    livro = {"titulo": titulo, "autor": autor, "ano": ano, "isbn": isbn}
    Livros.append(livro)
    print("Livro cadastrado:", livro)


def funcao_Registrar():
    nome_livro = entrada_registrar.get()

    encontrado = None
    for livro in Livros:
        if livro["titulo"] == nome_livro:
            encontrado = livro
            break

    if encontrado:
        Livros.remove(encontrado)
        Emprestados.append(encontrado)
        print("Empréstimo registrado:", encontrado)
    else:
        print("Erro: livro não encontrado na lista de disponíveis.")


def funcao_Devolver():
    nome_livro = entrada_devolver.get()

    encontrado = None
    for livro in Emprestados:
        if livro["titulo"] == nome_livro:
            encontrado = livro
            break

    if encontrado:
        Emprestados.remove(encontrado)
        Livros.append(encontrado)
        print("Devolução registrada:", encontrado)
    else:
        print("Erro: livro não está emprestado.")


def funcao_Listar():
    janela_lista = tk.Toplevel(janela)
    janela_lista.title("Lista de Livros")
    janela_lista.geometry("400x400")

    titulo_lista = tk.Label(janela_lista, text="Lista de Livros", font=("Arial", 14, "bold"))
    titulo_lista.pack(pady=10)

    for livro in Livros:
        texto = f"{livro['titulo']} - {livro['autor']} ({livro['ano']}) - Disponível"
        tk.Label(janela_lista, text=texto).pack()

    for livro in Emprestados:
        texto = f"{livro['titulo']} - {livro['autor']} ({livro['ano']}) - Emprestado"
        tk.Label(janela_lista, text=texto).pack()


def funcao_Buscar():
    nome_livro = entrada_buscar.get()

    for livro in Livros:
        if livro["titulo"] == nome_livro:
            print(f"'{nome_livro}' está disponível na biblioteca.")
            return

    for livro in Emprestados:
        if livro["titulo"] == nome_livro:
            print(f"'{nome_livro}' está emprestado no momento.")
            return

    print(f"'{nome_livro}' está indisponível na nossa biblioteca.")


def funcao_Ordenarlistagem():
    Livros.sort(key=lambda l: l["titulo"])
    print("Livros ordenados:", Livros)


import tkinter as tk

janela = tk.Tk()
janela.title("Conheciteca")
janela.geometry("800x700")
janela.grid_columnconfigure(0, weight=1)
janela.grid_columnconfigure(1, weight=1)

titulo = tk.Label(janela, text="Conheciteca", font=("Arial", 20, "bold"))
titulo.grid(row=0, column=0, columnspan=2, pady=10)

label_titulo = tk.Label(janela, text="Título do Livro:")
label_titulo.grid(row=1, column=0)
entrada_titulo = tk.Entry(janela)
entrada_titulo.grid(row=1, column=1)

label_autor = tk.Label(janela, text="Autor:")
label_autor.grid(row=2, column=0)
entrada_autor = tk.Entry(janela)
entrada_autor.grid(row=2, column=1)

label_ano = tk.Label(janela, text="Ano de Fabricação:")
label_ano.grid(row=3, column=0)
entrada_ano = tk.Entry(janela)
entrada_ano.grid(row=3, column=1)

label_isbn = tk.Label(janela, text="Código ISBN:")
label_isbn.grid(row=4, column=0)
entrada_isbn = tk.Entry(janela)
entrada_isbn.grid(row=4, column=1)

label_registrar = tk.Label(janela, text="Registrar empréstimo de Livro:")
label_registrar.grid(row=5, column=0)
entrada_registrar = tk.Entry(janela)
entrada_registrar.grid(row=5, column=1)

label_devolver = tk.Label(janela, text="Registrar Devolução:")
label_devolver.grid(row=6, column=0)
entrada_devolver = tk.Entry(janela)
entrada_devolver.grid(row=6, column=1)

label_buscar = tk.Label(janela, text="Buscar Livro:")
label_buscar.grid(row=7, column=0)
entrada_buscar = tk.Entry(janela)
entrada_buscar.grid(row=7, column=1)

botao_cadastrar = tk.Button(janela, text="Cadastrar", command=funcao_cadastrar)
botao_cadastrar.grid(row=1, column=2)

botao_Registrar = tk.Button(janela, text="Registrar", command=funcao_Registrar)
botao_Registrar.grid(row=5, column=2)

botao_Devolver = tk.Button(janela, text="Devolver", command=funcao_Devolver)
botao_Devolver.grid(row=6, column=2)

botao_Listar = tk.Button(janela, text="Listar", command=funcao_Listar)
botao_Listar.grid(row=8, column=0)

botao_Buscar = tk.Button(janela, text="Buscar", command=funcao_Buscar)
botao_Buscar.grid(row=7, column=2)

botao_Ordenar = tk.Button(janela, text="Ordenar", command=funcao_Ordenarlistagem)
botao_Ordenar.grid(row=8, column=1)

janela.mainloop()