from livro import Livro 
from usuario import Usuario

class Biblioteca:
    def __init__(self):
        self.biblioteca = {
            "acervo": [],
            "emprestados": []
            "usuarios": []
        }
    
    def adicionar_livro(self, livro: Livro):
        self.biblioteca["acervo"].append(livro)

    def remover_livro(self, livro: Livro):
        if livro in self.biblioteca["acervo"]:
            self.biblioteca["acervo"].remove(livro)
        else:
            print("Livro não encontrado no acervo.")

    def emprestar_livro(self, livro: Livro):
        if livro in self.biblioteca["acervo"]:
            self.biblioteca["acervo"].remove(livro)
            self.biblioteca["emprestados"].append(livro)
        else:
            print("Livro não disponível para empréstimo.")

    def devolver_livro(self, livro: Livro):
        if livro in self.biblioteca["emprestados"]:
            self.biblioteca["emprestados"].remove(livro)
            self.biblioteca["acervo"].append(livro)
        else:
            print("Este livro não está emprestado.")

    def listar_livros(self):
        print("\nLivros no acervo:")
        if self.biblioteca["acervo"]:
            for livro in self.biblioteca["acervo"]:
                print(f"- {livro}")
        else:
            print("Nenhum livro no acervo.")

    def listar_emprestados(self):
        print("\nLivros emprestados:")
        if self.biblioteca["emprestados"]:
            for livro in self.biblioteca["emprestados"]:
                print(f"- {livro}")
        else:
            print("Nenhum livro emprestado.")

    def adicionar_usuario(self, usuario: Usuario):
        if self.usuario not in usuarios:
            self.biblioteca["usuarios"].append(usuario)
            print("Usuário adicionado com sucesso!")
        else:
            print("Não foi possível adicionar o usuário, verifique se já existe")

    def remover_usuario(self, usuario: Usuario):
        if usuario in self.biblioteca["usuarios"]:
            self.biblioteca["usuarios"].remove(usuario)
        else:
            print("Usuário não encontrado .")
            
    def listar_usuarios(self):
        print("\nLista de Usuários:")
        if self.biblioteca["usuarios"]:
            for usuario in self.biblioteca["usuarios"]:
                print(f"- {usuario}")
        else:
            print("Nenhum usuário encontrado.")