import sql_funcoes as sf
import os 

NOMEDB = "agenda.db"
NOMETABELA = "Clientes"

#menu principal
def menuPincipal():
    os.system("cls")
    print("1 - INSERIR NOVO REGISTRO")
    print("2 - ATUALIZAR REGISTRO")
    print("3 - APAGAR REGISTRO")
    print("4 - CONSULTAR REGISTRO")
    print("5 - CONSULTAR REGISTRO POR ID")
    print("6 - SAIR")


#inseir dados
def menuInserir ():
    os.system("cls")

    print ("--------MENU INSERIR DADOS------")
    nome = input("digite seu nome: ")
    sobrenome = input("digite seu sobrenome: ")
    email = input("digite seu email: ")

    sf.inserirDados(NOMEDB,NOMETABELA, nome, sobrenome, email)

    print("registro feito com secesso")
    os.system("pause")

#atualizar dados
def menuAtualizar ():
    os.system("cls")

    print ("--------MENU ATUALIZAR DADOS------")
    
    print("--DIGITE O CAMPO DESEJADO OU ENTRER PARA CONTINUAR--")
    nome = input("digite seu nome: ")
    sobrenome = input("digite seu sobrenome: ")
    email = input("digite seu email: ")
    numRegistro = input("Digite o numero do registro: ")

    sf.atualizarDados(NOMEDB,NOMETABELA, nome, sobrenome, email, numRegistro)

    print("registro feito com secesso")
    os.system("pause")

#apagar dados
def menuApagar():
    os.system("cls")

    print ("--------MENU apagar DADOS------")
    numRegistro = input("Digite o numero do registro que você deseja apagar: ")
    os.system("cls")

    confirmar = input("digite --SIM-- para confirmar: ")
    if confirmar.lower() == "sim":
        sf.apagarDado(NOMEDB,NOMETABELA, numRegistro)
        print("registro apagado com sucesso")
    else:
        print("operação cancelada")

    
    os.system("pause")

def menuSelecionarTodos():
    os.system("cls")
    dados = sf.selecionarTodosDados(NOMEDB, NOMETABELA)
    print(f"{'ID':<5} | {'NOME':>20} | {'SOBRENOME':>20} | {'EMAIL':>20}")
    for dado in dados:
        print(f"{dado[0]:<5} | {dado[1]:>20} | {dado[2]:>20} | {dado[3]:>2}")

    os.system("pause")


def menuSelecionarTodosPorID():
    os.system("cls")

    numRegistro = input("Digite o numero do registro que deseja consultar: ")

    dados = sf.selecionarTodosDadosPorID(NOMEDB, NOMETABELA, numRegistro )
    
    print(f"{'ID':<5} | {'NOME':>20} | {'SOBRENOME':>20} | {'EMAIL':>20}")
    for dado in dados:
        print(f"{dado[0]:<5} | {dado[1]:>20} | {dado[2]:>20} | {dado[3]:>2}")
    os.system("pause")


def main ():
    
    sf.criarTabela(NOMEDB, NOMETABELA)
    opcao = 0 

    while opcao != 6:
        menuPincipal()

        opcao = int(input("digite a opção desejada: "))

        if opcao == 1:
            menuInserir()
            pass
        elif opcao == 2:
            menuAtualizar()
            pass
        elif opcao == 3:
            menuApagar()
            pass
        elif opcao == 4:
            menuSelecionarTodos()
            pass
        elif opcao == 5:
            menuSelecionarTodosPorID()
            pass
        elif opcao == 6:
            os.system("cls")
            print("Programa Finalizado")

        else:
            os.system("cls")
            print("OPÇÃO INVALIDA")
            os.system("pause")
            






if __name__ == "__main__":
    main()