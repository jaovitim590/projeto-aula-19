from controllers.usuario_controllers import Usuario_control

def show_menu_user():
    print("1 - Listar Usuarios")
    print("2 - Cadastrar Usuario")
    print("3 - Atualizar Usuario")
    print("4 - Desativar Usuario")
    print("9 - voltar")

def menu_user():
    while True:
        show_menu_user()
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            usuarios = Usuario_control.listar_users()
            for user in usuarios:
                print(f"""--------------------->
                      ID: {user.id} 
                      NOME: {user.nome}
                      EMAIL: {user.email}
                      TELEFONE: {user.telefone}
                      ATIVO: {user.ativo}""")

        elif escolha == "2":
            print("Abrindo Módulo de Gerenciamento de Produtos...")

        elif escolha == "3":
            print("Abrindo Módulo de Gerenciamento de Vendas...")

        elif escolha == "9":
            print("Saindo...")
            break
        else:
            print("Opção inválida, por favor, escolha uma opção válida.")
