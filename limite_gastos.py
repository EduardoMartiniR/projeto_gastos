gastos = []
limite = 50000

def adicionar_gastos():
    try:
        print()
        valor = float(input("Digite o valor do gasto: "))
        gastos.append(valor)
        print("Gasto adicionado com sucesso !\n")
    except:
        print("Digite apenas números\n")

def total_gastos():
    total = sum(gastos)
    print()
    print(f"Total de gastos = {total}\n")

def verificar_limite():
    total = sum(gastos)
    restante = limite - total

    print("\n----- RELATÓRIO -----")
    print(f"Total atual: R$ {total}")
    print(f"Limite: R$ {limite}")
    print(f"Restante: R$ {restante}")
    print("---------------------")

    if total > limite:
        print("A empresa ultrapassou o orçamento atual\n")
    else:
        print("A empresa está dentro do orçamento\n")

def encerrar_programa():
    print("\nSaindo do programa...\n")
     

while True:
    try:
        opcao_escolhida = int(input("Escolha uma opcao:" ))

        if opcao_escolhida == 1:
            adicionar_gastos()

        elif opcao_escolhida == 2:
            total_gastos()

        elif opcao_escolhida == 3:
            verificar_limite()

        elif opcao_escolhida == 4:
            encerrar_programa()
            break
        else:
            print('Opção inválida!')
    except:
        print("Digite apenas números !")
        