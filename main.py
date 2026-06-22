from criar_tabela import criar_tabela
from incluir import incluir
from listar import listar
from alterar import alterar
from excluir import excluir
from simular import simular


def menu():
    criar_tabela()

    while True:
        print("\nApostas da Copa 2026")
        print("-" * 22)
        print("1 - Incluir aposta")
        print("2 - Listar apostas")
        print("3 - Alterar aposta")
        print("4 - Excluir aposta")
        print("5 - Simular resultado")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            incluir()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            alterar()
        elif opcao == "4":
            excluir()
        elif opcao == "5":
            simular()
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    menu()
