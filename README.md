Conheciteca — Sistema de Gerenciamento de Biblioteca

Programa em Python com interface gráfica (Tkinter) para controlar o acervo de uma biblioteca: cadastro de livros, empréstimos, devoluções, listagem, busca e ordenação, com o catálogo salvo em arquivo CSV.

Funcionalidades principais:

- Cadastrar livro: título, autor, ano de publicação e ISBN. O livro entra automaticamente com status "disponível".
- Registrar empréstimo: muda o status do livro para "emprestado" (só funciona se o livro estiver disponível).
- Registrar devolução: muda o status de volta para "disponível" (só funciona se o livro estiver emprestado).
- Listar todos os livros: abre uma janela com o acervo completo e o status de cada livro.
- Buscar livro: procura por título OU autor (não precisa ser o nome exato, aceita parte do texto).
- Ordenar o catálogo: por título, autor ou ano, à escolha do usuário.
- Toda alteração (cadastro, empréstimo, devolução) é salva imediatamente em livros.csv, e o arquivo também é salvo ao fechar a janela.
