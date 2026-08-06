
# Função para funcionar cada botão.
def funcao_cadastrar():
    nome_livro = entrada_cadastro.get()
    print("Livro cadastrado:", nome_livro)
def funcao_Registrar():
    print("Botão clicado!")

def funcao_Devolver():
    print("Botão clicado!")

def funcao_Listar():
    print("Botão clicado!")

def funcao_Buscar():
    print("Botão clicado!")

def funcao_Ordenarlistagem():
    print("Botão clicado!")


import tkinter as tk
#janela vazia. obs: para criar falta a janela.mainloop()
janela = tk.Tk()
janela.title("Conheciteca") 
janela.geometry("800x700")  
janela.grid_columnconfigure(0, weight=1) # Centraliza o texto da janela.
janela.grid_columnconfigure(1, weight=1)

titulo = tk.Label(janela, text="Conheciteca", font=("Arial", 20, "bold"))# Função para centralizar o titulo na parte de cima.
titulo.grid(row=0, column=0, columnspan=2, pady=10)
# Funcões para ferar as opções da bibliteca digital.
label_nome = tk.Label(janela, text="Cadastrar Livro:")
label_nome.grid(row=1, column=0)

entrada_cadastro = tk.Entry(janela)
entrada_cadastro.grid(row=1, column=1)

label_nome = tk.Label(janela, text="Registrar emprestimo de Livro:")
label_nome.grid(row=2, column=0)

entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=2, column=1)

label_nome = tk.Label(janela, text="Registrar Devolução:")
label_nome.grid(row=3, column=0)

entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=3, column=1)

label_nome = tk.Label(janela, text="Listar livros:")
label_nome.grid(row=4, column=0)

entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=4, column=1)


label_nome = tk.Label(janela, text="Buscar Livro:")
label_nome.grid(row=5, column=0)

entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=5, column=1)

label_nome = tk.Label(janela, text="Ordenar listagem:")
label_nome.grid(row=6, column=0)

entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=6, column=1)

entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=1, column=1)
# Função para geral os botoes laterais que irão execultar os comandos
botao_cadastrar = tk.Button(janela, text="Cadastrar", command=funcao_cadastrar)
botao_cadastrar.grid(row=1, column= 2)

botao_Registrar = tk.Button(janela, text="Registrar", command=funcao_Registrar)
botao_Registrar.grid(row=2, column= 2)

botao_Devolver = tk.Button(janela, text="Devolver", command=funcao_Devolver)
botao_Devolver.grid(row=3, column= 2)

botao_Listar = tk.Button(janela, text="Listar", command=funcao_Listar)
botao_Listar.grid(row=4, column= 2)

botao_Buscar = tk.Button(janela, text="Buscar", command=funcao_Buscar)
botao_Buscar.grid(row=5, column= 2)

botao_Ordenar = tk.Button(janela, text="Ordenar", command=funcao_Ordenarlistagem)
botao_Ordenar.grid(row=6, column= 2)

janela.mainloop()