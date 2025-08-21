import abc

class Pessoa(abc.ABC):

    def __init__(self, nome, CPF):
        print("Iniciando Pessoa.\n")
        self._nome = nome
        #importante ter um verificador de CPF unico
        self._CPF = CPF


    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, nome):
        self._nome = nome
    
    @property
    def CPF(self):
        return self._CPF
    
    @CPF.setter
    def CPF(self, CPF):
        self._CPF = CPF


class Entregador(Pessoa):

    def __init__ (self, nome, CPF):
        super().__init__(nome, CPF)
        self._valor_entregas = 0

    @property
    def valor_entregas(self):
        return self._valor_entregas

    def receber_frete(self, valor):
        self._valor_entregas += valor

    
class Cliente(Pessoa):
    def __init__(self,nome, CPF):
        super().__init__(nome, CPF)
        self._endereco = []
        self._entrega_feita = False


    @property 
    def endereco(self):
        return self._endereco
    
    @endereco.setter
    def endereco(self,endereco):
        self._endereco = endereco


    def add_endereco(self, endereco):
        self._endereco.append(endereco)

    def mostrar_enderecos(self):
        cont = 0
        for endereco in self._endereco:
            print(f'{cont} - {endereco}')
            cont += 1
    
if __name__ == "__main__":
    entregador1 = Entregador('Jose', '1234', 10.00)
    cliente1 = Cliente('Maria', '456')
    cliente1.add_endereco('Rua a')

    print(cliente1.nome)
    print(entregador1._valor_entregas)