class Livro:
    def __init__(self, id_livro, titulo, autor):
        self.id = id_livro
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if not self.disponivel:
            return False
        self.disponivel = False
        return True

    def __str__(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"ID: {self.id} | {self.titulo} | {self.autor} | {status}"
