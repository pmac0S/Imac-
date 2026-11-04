valor = float(input("Digite o valor da compr (R$): "))
cupom = input("Digite o cupom de desconto: ")

if cupom == "CESAR" or cupom == "C4S@R":
    desconto = valor - (valor * 0.15)
    print (f"O valor de sua compra foi de R$ {desconto}")
    