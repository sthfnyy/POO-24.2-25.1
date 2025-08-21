import tkinter as tk
from tkinter import simpledialog, messagebox
from pessoa import Cliente, Entregador
from pedido import Pedido
from pizzaria import Pizzaria

pizzaria = Pizzaria()

def cadastrar_cliente():
    cpf = simpledialog.askstring("CPF", "Digite o CPF do cliente:")
    if cpf:
        if not pizzaria.buscar_cliente(cpf):
            nome = simpledialog.askstring("Nome", "Digite o nome:")
            endereco = simpledialog.askstring("Endereço", "Digite o endereço:")
            cliente = Cliente(nome, cpf)
            cliente.add_endereco(endereco)
            pizzaria.adicionar_cliente(cliente, cpf)
            messagebox.showinfo("Sucesso", f"Cliente {nome} cadastrado com sucesso!")
        else:
            messagebox.showerror("Erro", "CPF já utilizado!")

def cadastrar_entregador():
    cpf = simpledialog.askstring("CPF", "Digite o CPF do entregador:")
    if cpf:
        if not pizzaria.buscar_entregador(cpf):
            nome = simpledialog.askstring("Nome", "Digite o nome:")
            entregador = Entregador(nome, cpf)
            pizzaria.adicionar_entregador(entregador, cpf)
            messagebox.showinfo("Sucesso", f"Entregador {nome} cadastrado com sucesso!")
        else:
            messagebox.showerror("Erro", "CPF já utilizado!")

def adicionar_pedido():
    cpf = simpledialog.askstring("CPF", "Digite o CPF do cliente:")
    cliente = pizzaria.buscar_cliente(cpf)
    if cliente:
        enderecos = "\n".join([f"{i} - {e}" for i, e in enumerate(cliente.endereco)])
        id_endereco = simpledialog.askinteger("Endereços", f"Escolha o endereço:\n{enderecos}")
        if id_endereco is not None and 0 <= id_endereco < len(cliente.endereco):
            pedido = Pedido(cliente, cliente.endereco[id_endereco])
            pizzaria.adicionar_pedido(pedido)
            messagebox.showinfo("Sucesso", "Pedido adicionado à fila!")
        else:
            messagebox.showerror("Erro", "Endereço inválido.")
    else:
        messagebox.showerror("Erro", "Cliente não encontrado!")

def registrar_entrega():
    cpf = simpledialog.askstring("CPF", "Digite o CPF do entregador:")
    entregador = pizzaria.buscar_entregador(cpf)
    if entregador:
        resposta = messagebox.askyesno("Entrega", "Entrega foi realizada?")
        pizzaria.concluir_pedido(entregador, resposta)
    else:
        messagebox.showerror("Erro", "Entregador não encontrado!")

def exibir_pedidos_pendentes():
    pedidos = pizzaria.pendencias
    if pedidos:
        texto = "\n".join([f"{i+1} - Nome: {p.cliente.nome} | Endereço: {p.endereco}" for i, p in enumerate(pedidos)])
    else:
        texto = "Nenhum pedido pendente."
    messagebox.showinfo("Pedidos Pendentes", texto)

def exibir_historico():
    historico = pizzaria.historico
    if historico:
        texto = "\n".join([f"{i+1} - Nome: {p.cliente.nome} | Endereço: {p.endereco} | {'Entregue' if p.entrega_feita else 'Não entregue'}" for i, p in enumerate(historico)])
    else:
        texto = "Nenhum pedido no histórico."
    messagebox.showinfo("Histórico de Pedidos", texto)

def buscar_entregador():
    cpf = simpledialog.askstring("CPF", "Digite o CPF do entregador:")
    entregador = pizzaria.buscar_entregador(cpf)
    if entregador:
        messagebox.showinfo("Entregador Encontrado", f"{entregador.nome} - Valor de entregas: R$ {entregador.valor_entregas:.2f}")
    else:
        messagebox.showerror("Erro", "Entregador não encontrado!")

def adicionar_endereco_cliente():
    cpf = simpledialog.askstring("CPF", "Digite o CPF do cliente:")
    cliente = pizzaria.buscar_cliente(cpf)
    if cliente:
        endereco = simpledialog.askstring("Endereço", "Digite o novo endereço:")
        cliente.add_endereco(endereco)
        messagebox.showinfo("Sucesso", f"Endereço adicionado para {cliente.nome}.")
    else:
        messagebox.showerror("Erro", "Cliente não encontrado!")

# Janela principal
janela = tk.Tk()
janela.title("Sistema da Pizzaria")
janela.geometry("350x500")
janela.configure(bg="#ffefb9")

label = tk.Label(janela, text="Menu da Pizzaria", font=("Arial", 16), bg="#7b9971")
label.pack(pady=10)

btn1 = tk.Button(janela, text="1 - Cadastrar Cliente", width=30, command=cadastrar_cliente, bg="#ce6b5d")
btn2 = tk.Button(janela, text="2 - Cadastrar Entregador", width=30, command=cadastrar_entregador, bg="#ce6b5d")
btn3 = tk.Button(janela, text="3 - Adicionar Pedido à Fila", width=30, command=adicionar_pedido, bg="#ce6b5d")
btn4 = tk.Button(janela, text="4 - Registrar Entrega", width=30, command=registrar_entrega, bg="#ce6b5d")
btn5 = tk.Button(janela, text="5 - Exibir Pedidos Pendentes", width=30, command=exibir_pedidos_pendentes, bg="#ce6b5d")
btn6 = tk.Button(janela, text="6 - Exibir Histórico de Pedidos", width=30, command=exibir_historico, bg="#ce6b5d")
btn7 = tk.Button(janela, text="7 - Buscar Entregador", width=30, command=buscar_entregador, bg="#ce6b5d")
btn8 = tk.Button(janela, text="8 - Adicionar Endereço a Cliente", width=30, command=adicionar_endereco_cliente, bg="#ce6b5d")
btn0 = tk.Button(janela, text="0 - Sair", width=30, command=janela.quit, bg="#ce6b5d")

# Adiciona os botões à janela
for btn in [btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn0]:
    btn.pack(pady=5)

janela.mainloop()