from livro import Livro
from usuario import Usuario
from emprestimo import Emprestimo


class Biblioteca:
    def __init__(self):
        self.livros = {}
        self.usuarios = {}
        self.emprestimos = []

    def cadastrar_livro(self, identificador, titulo, autor):
        if identificador <= 0:
            raise ValueError("O ID deve ser um número inteiro positivo.")
        if identificador in self.livros:
            raise ValueError("Já existe um livro com esse ID.")
        if not titulo.strip() or not autor.strip():
            raise ValueError("Título e autor são obrigatórios.")
        livro = Livro(identificador, titulo.strip(), autor.strip())
        self.livros[identificador] = livro
        return livro

    def consultar_livro(self, identificador):
        if identificador not in self.livros:
            raise ValueError("Livro inexistente.")
        return self.livros[identificador]

    def listar_livros(self):
        return list(self.livros.values())

    def cadastrar_usuario(self, identificador, nome):
        if identificador <= 0:
            raise ValueError("O ID deve ser um número inteiro positivo.")
        if identificador in self.usuarios:
            raise ValueError("Já existe um usuário com esse ID.")
        if not nome.strip():
            raise ValueError("O nome é obrigatório.")
        usuario = Usuario(identificador, nome.strip())
        self.usuarios[identificador] = usuario
        return usuario

    def listar_usuarios(self):
        return list(self.usuarios.values())

    def realizar_emprestimo(self, id_usuario, id_livro):
        if id_usuario not in self.usuarios:
            raise ValueError("Usuário inexistente.")
        livro = self.consultar_livro(id_livro)
        livro.emprestar()
        emprestimo = Emprestimo(self.usuarios[id_usuario], livro)
        self.emprestimos.append(emprestimo)
        return emprestimo

    def listar_emprestimos(self):
        return list(self.emprestimos)

    def localizar_emprestimo_ativo(self, id_livro):
        self.consultar_livro(id_livro)
        for emprestimo in self.emprestimos:
            if emprestimo.livro.identificador == id_livro and emprestimo.status == "Ativo":
                return emprestimo
        if any(e.livro.identificador == id_livro for e in self.emprestimos):
            raise ValueError("Livro já devolvido: não possui empréstimo ativo.")
        raise ValueError("Livro sem empréstimo ativo.")

    def devolver_livro(self, id_livro):
        emprestimo = self.localizar_emprestimo_ativo(id_livro)
        emprestimo.devolver()
        emprestimo.livro.devolver()
        return emprestimo
