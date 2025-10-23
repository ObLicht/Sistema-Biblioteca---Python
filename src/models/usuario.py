class Usuario:
    def __init__(self, nome, id):
        self.nome = nome
        self.id = id

    def __str__(self):
        return f"{self.nome} : {self.id}"

    def validar_nome(self):
        if self.nome.replace(" ", "").isalpha():
            return True
        else:
            print("Nome inválido!")
            return False

    