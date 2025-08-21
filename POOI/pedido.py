from pessoa import Cliente, Entregador

class Pedido:
    def __init__(self, cliente, endereco):
        self._cliente = cliente
        self._endereco = endereco
        self._entrega_feita = False  # Status de entrega

    @property
    def cliente(self):
        return self._cliente
    
    @cliente.setter
    def cliente(self, cliente):
        self._cliente = cliente

    @property
    def endereco(self):
        return self._endereco

    @endereco.setter
    def endereco(self,endereco):
        self._endereco = endereco

    @property
    def entrega_feita(self):
        return self._entrega_feita
    
    @entrega_feita.setter
    def entrega_feita(self, entrega_feita):
        self._entrega_feita = entrega_feita

    def marcar_entrega_feita(self):
        self._entrega_feita = True

if __name__ == "__main__":
    cliente_1 = Cliente('Sthe','1')

    cliente_1.add_endereco('endereco_1')

    pedido1 = Pedido(cliente_1, cliente_1.endereco[0])

    print(pedido1.cliente)
    print(pedido1.endereco)
    print(pedido1.entrega_feita)

    pedido1.marcar_entrega_feita()

    print(pedido1.entrega_feita)

