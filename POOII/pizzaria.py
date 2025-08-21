from pedido import Pedido
from pessoa import Cliente, Entregador

class Pizzaria:
    def __init__(self):
        self._dicionario_de_clientes = {}
        self._dicionario_de_entregadores = {}
        self._lista_pedidos_pendentes = []  # Pedidos pendentes
        self._lista_pedidos_feitos = []  # Histórico de pedidos feitos
        self._valor_total_pizzaria = 0  # Valor total acumulado

    @property
    def pendencias(self):
        return self._lista_pedidos_pendentes

    @property
    def historico(self):
        return self._lista_pedidos_feitos

    @property
    def dicionario_de_clientes(self):
        return self._dicionario_de_clientes
    
    @dicionario_de_clientes.setter
    def dicionario_de_clientes(self, dicionario_de_clientes):
        self._dicionario_de_clientes = dicionario_de_clientes

    @property
    def dicionario_de_entregadores(self):
        return self._dicionario_de_entregadores

    @dicionario_de_entregadores.setter
    def dicionario_de_entregadores(self, dicionario_de_entregadores):
        self._dicionario_de_entregadores = dicionario_de_entregadores
    
    @property
    def lista_pedidos_pendentes(self):
        return self._lista_pedidos_pendentes

    @lista_pedidos_pendentes.setter
    def lista_pedidos_pendentes(self, lista_pedidos_pendentes):
        self._lista_pedidos_pendentes = lista_pedidos_pendentes

    def adicionar_cliente(self, cliente, cpf):
        self._dicionario_de_clientes[cpf] = cliente

    def buscar_cliente(self, cpf):
        if cpf in self._dicionario_de_clientes.keys():
            return self._dicionario_de_clientes[cpf]
        else:
            return False
        
    def adicionar_entregador(self, entregador, cpf):
        self._dicionario_de_entregadores[cpf] = entregador

    def buscar_entregador(self, cpf):
        if cpf in self._dicionario_de_entregadores.keys():
            return self._dicionario_de_entregadores[cpf]
        else:
            return False

    def adicionar_pedido(self, entrega):
        print('Pedido adicionado a fila de entrega.')
        self._lista_pedidos_pendentes.append(entrega)

    def concluir_pedido(self, entregador, entrega_feita):
        # Remove o primeiro pedido da fila (FIFO)
        if len(self._lista_pedidos_pendentes) > 0:
            entrega = self._lista_pedidos_pendentes.pop(0)
            # verifica se a entega foi feita
            if entrega_feita == True:
                self._valor_total_pizzaria += 20.00
                entregador.receber_frete(10.00)
                entrega.marcar_entrega_feita()
                print('Pedido entregue')
            self._lista_pedidos_feitos.append(entrega)

        else:
            print('Sem pedidos pendentes')

    def exibir_pedidos_pendentes(self):
        print("Pedidos Pendentes:")
        for pedido in self._lista_pedidos_pendentes:
            print(f"Cliente: {pedido.cliente.nome}, Endereço: {pedido.endereco}")

    def exibir_historico_pedidos(self):
        print("Histórico de Pedidos:")
        for pedido in self._lista_pedidos_feitos:
            print(f"Cliente: {pedido.cliente.nome}, Endereço: {pedido.endereco}, Entrega Feita: {pedido.entrega_feita}")

    def exibir_valor_total(self):
        print(f"Valor Total da Pizzaria: R$ {self._valor_total_pizzaria:.2f}")


if __name__ == "__main__":
    pizaria = Pizzaria()

    # adicionar_cliente
    pizzaria = Pizzaria()
    cliente = Cliente('João', '1')
    cliente.add_endereco('Rua A')

    pizaria.adicionar_cliente(cliente, cliente.CPF)

    print(pizaria.dicionario_de_clientes)
    
    # buscar_cliente
    print(pizaria.buscar_cliente(cliente.CPF))
    print(pizaria.buscar_cliente(-1))
    
    # adicionar_entregador
    entregador = Entregador('Carlos','2')
    pizaria.adicionar_entregador(entregador, entregador.CPF)
    print(pizaria._dicionario_de_entregadores)

    # buscar_entregador
    print(pizaria.buscar_entregador(entregador.CPF))
    print(pizaria.buscar_entregador('-1'))

    # adicionar_pedido
    pedido = Pedido(cliente, cliente.endereco)
    pizaria.adicionar_pedido(pedido)
    print(pizaria.lista_pedidos_pendentes)

    # concluir_pedido
    pizaria.concluir_pedido(entregador, True)
    print(entregador.valor_entregas)

    pedido_2 = Pedido(cliente, cliente.endereco)
    pizaria.adicionar_pedido(pedido_2)
    pizaria.concluir_pedido(entregador, False)
    print(entregador.valor_entregas)

    # exibir_pedidos_pendentes
    pedido_3 = Pedido(cliente, cliente.endereco)
    pizaria.adicionar_pedido(pedido_3)
    pizaria.exibir_pedidos_pendentes()
    pizaria.exibir_historico_pedidos()

    # exibir_valor_total
    pizaria.exibir_valor_total()