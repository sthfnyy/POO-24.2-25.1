from pessoa import Pessoa, Entregador, Cliente
from pedido import Pedido
from pizzaria import Pizzaria

pizzaria = Pizzaria()

while True:
    print('------Menu Pizzaria------')
    pizzaria.exibir_valor_total()
    print('1 - Cadastrar Cliente')
    print('2 - Cadastrar Entregador')
    print('3 - Adicionar Pedido Fila de Entrega')
    print('4 - Registrar Entrega')
    print('5 - Exibir Pedidos Pendentes')
    print('6 - Exibir Historico de Pedidos')
    print('7 - Buscar entregador')
    print('8 - Adicionar endereco a cliente')
    print('0 - Sair')

    op = int(input())

    if op == 1:
        
        print('------Cadastrar Cliente------')
        CPF = input('Digite o CPF: ')
       
        if pizzaria.buscar_cliente(CPF) == False:
            nome = input("Digite o Nome: ")
            endereco = input("Digite o Endereco: ")
            cliente = Cliente(nome, CPF) 
            cliente.add_endereco(endereco)
            pizzaria.adicionar_cliente(cliente,CPF)
            print(f"Cliente {nome} cadastrado com Sucesso!")
        else:
            print('CPF já utilizado')

    elif op == 2:
        print('------Cadastrar Entregador------')
        CPF = input('Digite o CPF: ')

        if pizzaria.buscar_entregador(CPF) == False:
            nome = input("Digite o Nome: ")
            entregador = Entregador(nome, CPF) 
            pizzaria.adicionar_entregador(entregador,CPF)
            print(f"Entregador {nome} cadastrado com Sucesso!")
        else:
            print('CPF já utilizado')

    elif op == 3:
        print("----Adicior pedidos a Fila de Entregas----")
        CPF = input('Digite o CPF do cliente: ')
       
        cliente = pizzaria.buscar_cliente(CPF)
        if cliente != False:
            cliente.mostrar_enderecos()
            id_endereco = int(input('Escolha o endereco:'))
            if len(cliente.endereco) > id_endereco:
                pedido = Pedido(cliente, cliente.endereco[id_endereco])
                pizzaria.adicionar_pedido(pedido)
                print('Pedido adicionado')
            else:
                print('Endereco invalido')
        else:
            print('Cliente nao encontrado')

    elif op == 4:
        print('----Registrar Entrega----')
        CPF = input('Digite o CPF do entregador: ')
        entregador = pizzaria.buscar_entregador(CPF)
        if entregador != False:
            op_entrega = int(input('Entrega feita(1=sim, 2=nao):'))
            entrega_feita = -1
            if op_entrega == 1:
                entrega_feita = True
            elif op_entrega == 2:
                entrega_feita = False
            
            # Tratamento para valor diferente de 1 e 2
            if entrega_feita != -1:
                pizzaria.concluir_pedido(entregador, entrega_feita)
            else:
                print('Valor invalido')
        else:
            print('Entregador nao encontrado!')

    elif op == 5:
        print('----Exibir Pedidos Pendentes----')
        pizzaria.exibir_pedidos_pendentes()

    elif op== 6:
        print('----Exibir Historico de Pedidos----')
        pizzaria.exibir_historico_pedidos()

    elif op == 7:
        print("----Buscar Entregador------")
        CPF = input('Digite o CPF: ')
        entregador = pizzaria.buscar_entregador(CPF)
        if entregador != False:
            print(f'Entregador o {entregador.nome} possui {entregador.valor_entregas}.')
        else:
            print('Entregador não encontrado')

    elif op == 8:
        print('------Adicionar Endereco ao Cliente------')
        CPF = input('Digite o CPF: ')
        cliente = pizzaria.buscar_cliente(CPF)
        if cliente != False:
            endereco = input('Digite o Endereco:')
            cliente.add_endereco(endereco)
            print(f'Adicionar o endereco {endereco} ao cliente {cliente.nome}.')
        else:
            print('Cliente não encontrado')
    elif op == 0:
        print('Encerrando programa.')
        break
    