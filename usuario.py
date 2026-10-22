class Usuario:
    def __init__(self, id_usuario, nome):
        self.id = id_usuario
        self.nome = nome

    def __str__(self):
        return f"ID: {self.id} | Nome: {self.nome}"
