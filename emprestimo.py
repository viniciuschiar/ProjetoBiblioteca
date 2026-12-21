from datetime import date


class Emprestimo:
    def __init__(self, usuario, livro):
        self.usuario = usuario
        self.livro = livro
        self.data_emprestimo = date.today()
        self.status = "Ativo"
        self.data_devolucao = None

    def devolver(self):
        if self.status != "Ativo":
            raise ValueError("Este empréstimo já foi devolvido.")
        self.status = "Devolvido"
        self.data_devolucao = date.today()

    def __str__(self):
        resumo = (
            f"Usuário: {self.usuario.nome} (ID {self.usuario.identificador}) | "
            f"Livro: {self.livro.titulo} (ID {self.livro.identificador}) | "
            f"Empréstimo: {self.data_emprestimo:%d/%m/%Y} | Status: {self.status}"
        )
        if self.data_devolucao is not None:
            resumo += f" | Devolução: {self.data_devolucao:%d/%m/%Y}"
        return resumo
