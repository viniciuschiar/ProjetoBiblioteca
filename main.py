from biblioteca import Biblioteca


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")


def main():
    biblioteca = Biblioteca()

    while True:
        print("\n===== BIBLIOTECA =====")
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Consultar livro")
        print("4 - Cadastrar usuário")
        print("5 - Listar usuários")
        print("6 - Realizar empréstimo")
        print("7 - Listar empréstimos")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            titulo = input("Título do livro: ").strip()
            autor = input("Autor do livro: ").strip()
            if titulo and autor:
                biblioteca.cadastrar_livro(titulo, autor)
            else:
                print("Título e autor não podem ficar vazios.")
        elif opcao == "2":
            biblioteca.listar_livros()
        elif opcao == "3":
            biblioteca.consultar_livro(ler_inteiro("ID do livro: "))
        elif opcao == "4":
            nome = input("Nome do usuário: ").strip()
            if nome:
                biblioteca.cadastrar_usuario(nome)
            else:
                print("O nome não pode ficar vazio.")
        elif opcao == "5":
            biblioteca.listar_usuarios()
        elif opcao == "6":
            id_usuario = ler_inteiro("ID do usuário: ")
            id_livro = ler_inteiro("ID do livro: ")
            biblioteca.realizar_emprestimo(id_usuario, id_livro)
        elif opcao == "7":
            biblioteca.listar_emprestimos()
        elif opcao == "0":
            print("Encerrando o sistema. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
