from biblioteca import Biblioteca


def ler_id(mensagem):
    try:
        return int(input(mensagem))
    except ValueError:
        raise ValueError("Informe um ID numérico inteiro.") from None


def exibir_lista(registros, mensagem_vazia):
    if not registros:
        print(mensagem_vazia)
    else:
        for registro in registros:
            print(registro)


def main():
    biblioteca = Biblioteca()
    while True:
        print("""
========== PROJETO BIBLIOTECA - SPRINT 3 ==========
1 - Cadastrar livro
2 - Listar livros
3 - Consultar livro
4 - Cadastrar usuário
5 - Listar usuários
6 - Realizar empréstimo
7 - Listar empréstimos
8 - Devolver livro
0 - Sair
================================================""")
        opcao = input("Escolha uma opção: ").strip()
        try:
            if opcao == "1":
                identificador = ler_id("ID do livro: ")
                titulo = input("Título: ")
                autor = input("Autor: ")
                biblioteca.cadastrar_livro(identificador, titulo, autor)
                print("Livro cadastrado com sucesso.")
            elif opcao == "2":
                exibir_lista(biblioteca.listar_livros(), "Nenhum livro cadastrado.")
            elif opcao == "3":
                print(biblioteca.consultar_livro(ler_id("ID do livro: ")))
            elif opcao == "4":
                identificador = ler_id("ID do usuário: ")
                nome = input("Nome: ")
                biblioteca.cadastrar_usuario(identificador, nome)
                print("Usuário cadastrado com sucesso.")
            elif opcao == "5":
                exibir_lista(biblioteca.listar_usuarios(), "Nenhum usuário cadastrado.")
            elif opcao == "6":
                id_usuario = ler_id("ID do usuário: ")
                id_livro = ler_id("ID do livro: ")
                biblioteca.realizar_emprestimo(id_usuario, id_livro)
                print("Empréstimo realizado com sucesso.")
            elif opcao == "7":
                exibir_lista(biblioteca.listar_emprestimos(), "Nenhum empréstimo registrado.")
            elif opcao == "8":
                id_livro = ler_id("ID do livro: ")
                emprestimo = biblioteca.devolver_livro(id_livro)
                print(f"Livro devolvido com sucesso em {emprestimo.data_devolucao:%d/%m/%Y}.")
            elif opcao == "0":
                print("Programa encerrado.")
                break
            else:
                print("Opção inválida. Tente novamente.")
        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
