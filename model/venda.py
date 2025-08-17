from datetime import date

class Venda:
    def __init__(self,id : int, id_produto: int, id_usuario: int, data_feita: date):
        self.id = id
        self.id_produto= id_produto
        self.id_usuario= id_usuario
        self.data_feita= data_feita