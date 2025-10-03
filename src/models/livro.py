class Livro:
    def __init__(self, titulo, autor, anoPublicacao):
        self.titulo = titulo
        self.autor = autor
        self.anoPublicacao = anoPublicacao

    def __str__(self):
        return f"{self.titulo}: ({self.autor}, {self.anoPublicacao})"
