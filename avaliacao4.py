saldo = float(input("Digite o saldo inicial: "))

while True: 
    print("1 - Consultar Saldo")
    print("2 - Sacar Valor")
    print("3 - Depositar valor")
    print("4 - Sair")
    op = int(input("Opcão: "))

    if op == 1:
        print("Salado:", saldo)

    elif op == 2:
        valor = float(input("Saque: "))
        if valor <= saldo:
            saldo -= valor
        
        else:
            print("Saldo Insuficiente")

    elif op == 3:
        valor = float(input("Deposito: "))
        saldo += valor
    
    elif op == 4:
        break

