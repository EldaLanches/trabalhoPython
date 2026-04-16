from models.jogo import Jogo
from services.jogo_service import salvar, carregar

Jogo = carregar()

print("=== SISTEMA DE JOGOS ===")

while True:
    print("\nMENU")
    print("\n1 - Adicionar jogo")
    print("2 - Listar jogos")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        print("\nAdicionar jogo")
        nome = input("Nome Do Jogo: ")
        genero = input("Gênero: ")
        ano = input("Ano: ")

        jogo = Jogo(nome, genero, ano)
        jogo.append(jogo)
        salvar_Jogo(jogo)
        print("Jogo cadastrado com sucesso!")
        pass

    elif opcao == "2":

        print("\nLista de Jogos")
        if len(jogos) == 0:
            print("Nenhum jogo cadastrado!")
        else:
            for i , jogo in enumerate(jogos):
                print("\nJogo", i)
                jogo.exibir()

    elif opcao == "3":
        print("Saindo...")
        break
    else:
        print("Opção inválida! Tente novamente.")
