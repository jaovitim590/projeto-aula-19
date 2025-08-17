from views.menu_usuario import menu_user

def mostrar_menu():
    print("\n--- Menu de Gerenciamento de Vendas ---")
    print("1 - Módulo de Gerenciamento de Usuarios")
    print("2 - Módulo de Gerenciamento de Produtos")
    print("3 - Módulo de Gerenciamento de Vendas")
    print("9 - Sair")


def menu():
    while True:
        mostrar_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            print("Abrindo Módulo de Gerenciamento de Usuarios..")
            menu_user()
        elif escolha == "2":
            print("Abrindo Módulo de Gerenciamento de Produtos...")

        elif escolha == "3":
            print("Abrindo Módulo de Gerenciamento de Vendas...")

        elif escolha == "9":
            print("Saindo...")
            break
        else:
            print("Opção inválida, por favor, escolha uma opção válida.")

# Executar o menu
menu()
