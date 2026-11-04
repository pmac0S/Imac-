#QUESTÃO CONCENSIONÁRIA:
compra = float(input("Digite o valor da compra do carro (R$): "))
taxa = float(input("Digite a taxa de depreciação anual (%): "))

valor_ano1 = compra - (compra * taxa / 100)
valor_ano2 = valor_ano1 - (valor_ano1 * taxa / 100)

print (f"O valor da compra do carro foi: {compra:.3f}") #O .2f siginifa que o valor vai até 2 casas deciamis.
#OBS MUITO IMPORTANTE: PARA VOCÊ FAZER ESSE NEGÓCIO DE .2 VOCÊ OBRIGATORIAMENTE PRECISA TER COLOCADO DOIS PONTO ANTES ASSIM :.2F
print(f"O valor após 1 ano foi de: {valor_ano1:.3f}")
print(f"O valor após 2 ano foi de: {valor_ano2:.3f}")