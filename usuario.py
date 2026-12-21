class Usuario:
    def __init__(self, identificador, nome):
        self.identificador = identificador
        self.nome = nome

    def __str__(self):
        return f"ID: {self.identificador} | Nome: {self.nome}"
