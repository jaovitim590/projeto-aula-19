class Usuario:
    def __init__(self, id:int, nome : str, email: str, cpf: str, telefone: str, ativo: bool):
        self.id = id
        self.nome = nome
        self.email = email
        self.cpf = cpf
        self.telefone = telefone
        self.ativo = ativo