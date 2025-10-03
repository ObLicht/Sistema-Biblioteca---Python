from models.biblioteca import Biblioteca

def exibir_menu():
    print("\n--- MENU ---")
    print("1. Cadastrar livro")
    print("2. Cadastrar usuário")
    print("3. Emprestar livro")
    print("4. Devolver livro")
    print("5. Listar livros disponíveis")
    print("6. Listar livros emprestados")
    print("7. Listar usuários")
    print("0. Sair")

def main():
    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ")

        match escolha:
            case "1":
                print("Cadastrar livro selecionado.")
                
            case "2":
                print("Cadastrar usuário selecionado.")
            case "3":
                print("Emprestar livro selecionado.")
            case "4":
                print("Devolver livro selecionado.")
            case "5":
                print("Listar livros disponíveis:")
            case "6":
                print("Listar livros emprestados:")
            case "7":
                print("Listar usuários:")
            case "0":
                print("Fim")
                break
            case _:
                print("Opção inválida! Tente novamente.")
