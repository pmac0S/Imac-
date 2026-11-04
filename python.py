nome = "Pedro" #OBS: você esqueceu as aspas, não pode esquecer delas para definir uma variável
idade = 19
cidade = "recife"
pais = "Brasil" 
print(f"O meu nome é: {nome}. Eu tenho {idade} anos. Moro em {cidade} e meu país do coração é o {pais}") #OBS: para a saída de dados do terminal você se esqueceu da f-string
#OBS: a f-string é fundamental para não ter erro de sintaxe na saída de dados
print (f"Olá {nome}")
#OBS: se você não coloca a f-string, o python entende que tudo oque você colocar dentro da print será dito, inclusivo símbolos como parenteses, chaves, aspas

nome2 = input("Digite o seu nome: ")
idade2 = int(input("Digite a sua idade: "))
cidade2 = input("Digite a sua cidade: ")
pais2 = input("Digite o seu país de origem: ")
print (f"O seu nome é: {nome2.upper()}")
print (f"A sua idade é: {idade2}")
print (f"A sua cidade é: {cidade2.upper()}")
print (f"O seu país de origem é: {pais2.upper()}")

#quando for usar o .upper lembre-se de colocar os parentese .upper()

print ("\n Inserção de valores")
num = int(input("Digite um número: "))
print ("o número digitado foi: ",num)

nome = input("Digite o nome do cliente: ")
pedido = int(input("Digite o número do pedido: "))
compra = float(input("Digite o valor da compra: "))
pagamento = input("O pagamento será a vista ou parcelado: ")
print (f"o nome do cliente é {nome}, o número do pedido é {pedido}, o valor da compra é {compra}, e por fim o pagamento será {pagamento}")

