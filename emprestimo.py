from datetime import date


class Emprestimo:
    def __init__(self, usuario, livro):
        self.usuario = usuario
        self.livro = livro
        self.data = date.today()
        self.status = "Ativo"

    def __str__(self):
        return (
            f"Livro: {self.livro.titulo} | Usuário: {self.usuario.nome} | "
            f"Data: {self.data.strftime('%d/%m/%Y')} | Status: {self.status}"
        )
