from livro import Livro
from usuario import Usuario
from biblioteca import Biblioteca


biblioteca = Biblioteca()


while True:
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Consultar livro")
    print("4 - Cadastrar usuário")
    print("5 - Listar usuários")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        id = input("Digite o ID do livro: ")
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor do livro: ")

        livro = Livro(id, titulo, autor)
        biblioteca.cadastrar_livro(livro)

    elif opcao == "2":
        biblioteca.listar_livros()

    elif opcao == "3":
        id = input("Digite o ID do livro: ")
        biblioteca.consultar_livro(id)

    elif opcao == "4":
        id = input("Digite o ID do usuário: ")
        nome = input("Digite o nome do usuário: ")

        usuario = Usuario(id, nome)
        biblioteca.cadastrar_usuario(usuario)

    elif opcao == "5":
        biblioteca.listar_usuarios()

    elif opcao == "0":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")