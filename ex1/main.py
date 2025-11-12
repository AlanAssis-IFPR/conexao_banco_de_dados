import bib

while(True):
    op = int(input("""
Escolha uma opção: 
1. Cadastrar Produto  
2. Alterar Produto  
3. Excluir Produto 
4. Listar Todos os Produtos 
5. Sair
Digite: """))

    if(op == 1):
        nome = input("Digite o nome do produto: ")
        preco = float(input("Digite o preço do produto: "))
        data_validade = input("Digite a data de validade do produto: ")
        valores = (nome, preco, data_validade)
        bib.insert(valores)

    if(op == 2):
        id = int(input("Qual o ID do produto que será alterado: "))
        nome = input("Digite o novo nome do produto: ")
        preco = float(input("Digite o novo preço do produto: "))
        data_validade = input("Digite a nova data de validade do produto: ")
        valores = (nome, preco, data_validade, id)    
        bib.update(valores)
    
    if(op == 3):
        nome = input("Digite o nome do produto que será excluído: ")
        nome = (nome,)
        bib.delete(nome)
    
    if(op == 4):
        bib.select()

    if(op == 5):
        bib.fechar()
        break