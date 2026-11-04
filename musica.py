# CAIXA DE MÚSICA or PLAYLIST DE MÚSICA:
# POSSUI ESTRUTURA DE REPETIÇÃO
while True: #while tru é uma estrutura de repetição, tudo oque estiver dentro do código vai se repetir. Mesmo você não dizendo quantas vezes vai se repetir.
    valor1 = int(input("Digite o primeiro valor: "))
    valor2 = int(input("Digite o segundo valor: "))

    soma = valor1 + valor2

    if soma == 0:
        print("Sua música é: Cheira de Manias.")
    elif soma == 1:
        print("Sua música é: Me leva junto com você.")
    elif soma == 2:
        print("Sua música é: Tarde demais.")
    elif soma == 3:
        print("Sua música é: Quando te encontrei.")
    elif soma == 4:
        print("Sua música é: Deus me livre.")
    elif soma == 5:
        print("Sua música é: Ciúme de você.")
    elif soma == 6:
        print("Sua música é: Cigana.")
    else:
        print("Número não identificado!")

    print()
    


