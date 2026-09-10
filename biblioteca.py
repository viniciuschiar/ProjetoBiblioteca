class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []

    def cadastrar_livro(self, livro):
        for item in self.livros:
            if item.id == livro.id:
                print("Erro: já existe um livro com esse ID.")
                return

        self.livros.append(livro)
        print("Livro cadastrado com sucesso!")

    def cadastrar_usuario(self, usuario):
        for item in self.usuarios:
            if item.id == usuario.id:
                print("Erro: já existe um usuário com esse ID.")
                return

        self.usuarios.append(usuario)
        print("Usuário cadastrado com sucesso!")

    def listar_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado.")
            return

        print("\n--- LIVROS CADASTRADOS ---")
        for livro in self.livros:
            print(livro)

    def listar_usuarios(self):
        if not self.usuarios:
            print("Nenhum usuário cadastrado.")
            return

        print("\n--- USUÁRIOS CADASTRADOS ---")
        for usuario in self.usuarios:
            print(usuario)

    def consultar_livro(self, id):
        for livro in self.livros:
            if livro.id == id:
                print("\n--- LIVRO ENCONTRADO ---")
                print(livro)
                return

        print("Livro não encontrado.")