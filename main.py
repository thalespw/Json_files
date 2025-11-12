
import os # Limpar Tela do Terminal
import time # utilizar o delay

compras = {'lista1':[('Produto 1',250),('Produto 2',120),('Produto 3',30)]}
opt = 0

def limpar_tela():
    os.system('cls')


#print("Digite a opção desejada:\n1. Adcionar ítem\n2. Remover ítem\n3. Visualizar lista\n4. Encerrar"))
limpar_tela()
def menu():
    limpar_tela()
    for listas in compras:
        print(listas)
    opt =int(input("Digite a opção desejada:\n1. Adcionar ítem\n2. Remover ítem\n3. Visualizar lista\n4. Encerrar\n"))
    return opt


while True:

    opt = menu()
    
    if opt ==1:
        limpar_tela()
        lista = input("Informe o nome da lista:\n")
        if lista in compras:
            item = input('Digite o nome do produto:\n')
            quantidade = int(input('Informe a quantidade:\n'))
            compras[lista].append((item,quantidade))
            for item,quantidade in compras[lista]:
                print(item,quantidade) 

    if opt == 3:
        pesquisa_lista = input("Informe o nome da lista:\n")
        if pesquisa_lista in compras:
            limpar_tela()
            print(f'Produtos dentro da {pesquisa_lista}')
            for produto,preco in compras[pesquisa_lista]:
                print(produto,preco)
        sub_menu = input(f'\n\nDigite a opção desejada para {pesquisa_lista}:\n1. Adicionar ítem\n2. Remover ítem\n3. Editar ítem\n4. Voltar ao Menu Principal\n')    
        if sub_menu == 4:
            pass
        
    if opt ==4:
        break

