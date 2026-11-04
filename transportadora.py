#tarefa da aula 7: transportadora
peso = float(input("Digite o peso do pacote (kg): "))
distancia = float(input("Digite a distância da entrega (km): "))
regiao = input("Digite a região da entrega (Norte, Sul, Nordeste, Sudeste, Centro-Oeste): ")

if regiao == "nordeste": 
    if peso > 10:
        print (f"Frete: R$ {5.00 +(peso - 10) * 0.50: .2f}")
    else:
        print (f"Frete: R$ {5.00: .2f}")
elif regiao == "norte":
    if peso > 10:
        print (f"Frete: R$ {12.00 + (peso - 10) * 1.00: .2f}")
    else: 
        print (f"Frete: R$ {12.00: .2f}")
elif regiao == "sul" or regiao == "sudeste" or regiao == "centro-oeste":
    if distancia > 500:
        print (f"Frete: R$ {8.00 + (distancia - 500) * 0.05: .2f}")
    else:
        print (f"Frete: R$ {8.0: .2f}")
else:
    print ("Região inválida!")

   