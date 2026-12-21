class Livro:
    def __init__(self, identificador, titulo, autor):
        self.identificador = identificador
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if not self.disponivel:
            raise ValueError("Livro indisponível para empréstimo.")
        self.disponivel = False

    def devolver(self):
        self.disponivel = True

    def __str__(self):
        situacao = "Disponível" if self.disponivel else "Emprestado"
        return f"ID: {self.identificador} | {self.titulo} | Autor: {self.autor} | {situacao}"
