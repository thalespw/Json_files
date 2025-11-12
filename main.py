
import os # Limpar Tela do Terminal
import time # utilizar o delay

compras = {'Lista 1':[('Produto 1',250)]}
opt = 0

def limpar_tela():
    os.system('cls')


#print("Digite a opção desejada:\n1. Adcionar ítem\n2. Remover ítem\n3. Visualizar lista\n4. Encerrar"))
limpar_tela()
while opt != 4:
    
    for listas in compras:
        print(listas)

    opt =int(input("Digite a opção desejada:\n1. Adcionar ítem\n2. Remover ítem\n3. Visualizar lista\n4. Encerrar\n"))
    if opt ==1:
        limpar_tela()
        print("Opção Inválida")
        time.sleep(3)
        limpar_tela()

    if opt == 3:
        pesquisa_lista = input("Informe o nome da lista:\n")
        if pesquisa_lista in compras:
            print(pesquisa_lista)
            for produto,preco in compras[pesquisa_lista]:
                print(produto,preco)
    if opt ==4:
        pass

def adicionar_item(compras, item, quantidade):

    pass

def remover_item(compras, item):
    pass

def visualizar_compras(compras):
    pass

def salvar_compras(compras, nome_arquivo):
    pass

def carregar_compras(nome_arquivo):
    pass

def gerenciar_compras(compras):
    pass

def main():
    pass