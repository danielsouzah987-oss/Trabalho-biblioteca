Livros = []
Emprestados = []

# Função para funcionar cada botão.
def funcao_cadastrar():
    nome_livro = entrada_cadastro.get()
    Livros.append(nome_livro)
    print("Livro cadastrado:", nome_livro)
    print("Livros disponíveis:", Livros)

def funcao_Registrar():
    nome_livro = entrada_registrar.get()
    if nome_livro in Livros:
        Livros.remove(nome_livro)
        Emprestados.append(nome_livro)
        print("Empréstimo registrado:", nome_livro)
    else:
        print("Erro: livro não encontrado na lista de disponíveis.")


def funcao_Devolver():
    nome_livro = entrada_devolver.get()
    if nome_livro in Emprestados:
        Emprestados.remove(nome_livro)
        Livros.append(nome_livro)
        print("Devolução registrada:", nome_livro)
    else:
        print("Erro: livro não está emprestado.")

def funcao_Listar():
    print("Livros disponíveis:", Livros)
    print("Livros emprestados:", Emprestados)

def funcao_Buscar():
    nome_livro = entrada_buscar.get()

    if nome_livro in Livros:
        print(f"'{nome_livro}' está disponível na biblioteca.")
    elif nome_livro in Emprestados:
        print(f"'{nome_livro}' está emprestado no momento.")
    else:
        print(f"'{nome_livro}' está indisponível na nossa biblioteca.")


def funcao_Ordenarlistagem():
    Livros.sort()
    print("Livros ordenados:", Livros)


import tkinter as tk

janela = tk.Tk()
janela.title("Conheciteca")
janela.geometry("800x700")
janela.grid_columnconfigure(0, weight=1)
janela.grid_columnconfigure(1, weight=1)

titulo = tk.Label(janela, text="Conheciteca", font=("Arial", 20, "bold"))
titulo.grid(row=0, column=0, columnspan=2, pady=10)

label_cadastro = tk.Label(janela, text="Cadastrar Livro:")
label_cadastro.grid(row=1, column=0)
entrada_cadastro = tk.Entry(janela)
entrada_cadastro.grid(row=1, column=1)

label_registrar = tk.Label(janela, text="Registrar emprestimo de Livro:")
label_registrar.grid(row=2, column=0)
entrada_registrar = tk.Entry(janela)
entrada_registrar.grid(row=2, column=1)

label_devolver = tk.Label(janela, text="Registrar Devolução:")
label_devolver.grid(row=3, column=0)
entrada_devolver = tk.Entry(janela)
entrada_devolver.grid(row=3, column=1)

label_listar = tk.Label(janela, text="Listar livros:")
label_listar.grid(row=4, column=0)
entrada_listar = tk.Entry(janela)
entrada_listar.grid(row=4, column=1)

label_buscar = tk.Label(janela, text="Buscar Livro:")
label_buscar.grid(row=5, column=0)
entrada_buscar = tk.Entry(janela)
entrada_buscar.grid(row=5, column=1)

label_ordenar = tk.Label(janela, text="Ordenar listagem:")
label_ordenar.grid(row=6, column=0)
entrada_ordenar = tk.Entry(janela)
entrada_ordenar.grid(row=6, column=1)

botao_cadastrar = tk.Button(janela, text="Cadastrar", command=funcao_cadastrar)
botao_cadastrar.grid(row=1, column=2)

botao_Registrar = tk.Button(janela, text="Registrar", command=funcao_Registrar)
botao_Registrar.grid(row=2, column=2)

botao_Devolver = tk.Button(janela, text="Devolver", command=funcao_Devolver)
botao_Devolver.grid(row=3, column=2)

botao_Listar = tk.Button(janela, text="Listar", command=funcao_Listar)
botao_Listar.grid(row=4, column=2)

botao_Buscar = tk.Button(janela, text="Buscar", command=funcao_Buscar)
botao_Buscar.grid(row=5, column=2)

botao_Ordenar = tk.Button(janela, text="Ordenar", command=funcao_Ordenarlistagem)
botao_Ordenar.grid(row=6, column=2)

janela.mainloop()