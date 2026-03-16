menu = """   -   -   -   -   Sistema Bancário CENTRAL   -   -   -   -   
                O que você deseja fazer hoje?
        1  |  Depósito  /  2  |  Saque  /  3 | Extrato  /  4  |  Sair
        Selecione um número: """
saldo = 0 
limite = 500
extrato = ""
numero_saques = 0
limite_saques = 2
        
while True:
    opcao = input(menu)
    if opcao == "1":
        valor_deposito = float(input("Informe o valor do depósito: "))
        if valor_deposito > 0:
            saldo += valor_deposito
            extrato += f"Depósito efetuado: R$ {valor_deposito:.2f}\n"
            print("Operação de depósito realizada com sucesso!")
        else:
            print("Operação falhou! Digite um valor maior que zero.")

    elif opcao == '2':
        valor_saque = float(input("Informe o valor do saque: "))
        excedeu_saldo = valor_saque > saldo
        excedeu_limite = valor_saque > limite
        excedeu_saques = numero_saques >= limite_saques
        if excedeu_saldo:
            print("Você Excedeu seu atual saldo")
        elif excedeu_limite:
            print("Você ultrapassou seu atual limite.")
        elif excedeu_saques:
            print("Você não possui mais saques disponíveis")
        elif valor_saque > 0: 
            saldo -= valor_saque
            extrato += f'Saque: R$ {valor_saque:.2f}\n'
            numero_saques += 1
        else: 
            print("O Atual valor solicitado é negativado a ( 0 )")
    elif opcao == "3":
        print("\n   -      -      -      -      -   Extrato Bancário   -      -      -      -      -   ")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("   -      -      -      -      -      -      -      -   ")
    elif opcao == "4":
        break
    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
