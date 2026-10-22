from livro import Livro
from usuario import Usuario
from emprestimo import Emprestimo


class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []
        self.emprestimos = []
        self.proximo_id_livro = 1
        self.proximo_id_usuario = 1

    def cadastrar_livro(self, titulo, autor):
        livro = Livro(self.proximo_id_livro, titulo, autor)
        self.livros.append(livro)
        self.proximo_id_livro += 1
        print(f"Livro cadastrado com ID {livro.id}.")

    def listar_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado.")
            return
        for livro in self.livros:
            print(livro)

    def consultar_livro(self, id_livro):
        for livro in self.livros:
            if livro.id == id_livro:
                print(livro)
                return
        print("Livro não encontrado.")

    def cadastrar_usuario(self, nome):
        usuario = Usuario(self.proximo_id_usuario, nome)
        self.usuarios.append(usuario)
        self.proximo_id_usuario += 1
        print(f"Usuário cadastrado com ID {usuario.id}.")

    def listar_usuarios(self):
        if not self.usuarios:
            print("Nenhum usuário cadastrado.")
            return
        for usuario in self.usuarios:
            print(usuario)

    def realizar_emprestimo(self, id_usuario, id_livro):
        usuario = next((u for u in self.usuarios if u.id == id_usuario), None)
        if usuario is None:
            print("Usuário não encontrado. Empréstimo não realizado.")
            return

        livro = next((l for l in self.livros if l.id == id_livro), None)
        if livro is None:
            print("Livro não encontrado. Empréstimo não realizado.")
            return

        if not livro.disponivel:
            print("Livro indisponível: já está emprestado.")
            return

        livro.emprestar()
        emprestimo = Emprestimo(usuario, livro)
        self.emprestimos.append(emprestimo)
        print("Empréstimo realizado com sucesso.")

    def listar_emprestimos(self):
        if not self.emprestimos:
            print("Nenhum empréstimo realizado.")
            return
        for emprestimo in self.emprestimos:
            print(emprestimo)
