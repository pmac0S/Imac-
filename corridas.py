corridas_caras = 0
corridas_baratas = 0

for i in range (1,11):
    print (f"\n corridas {i}:")
    distancia = float(input("Distância em km: "))
    tempo = float(input("Tempo em minutos: "))

valor_corrida = (distancia * 2.50) + (tempo * 0.30)
print (f"Valor da corrida: R${valor_corrida:.2f}")

if valor_corrida >= 30.00:
    corridas_caras += 1
    print ("CORRIDA CARA!")
else:
    corridas_baratas += 1
    print ("CORRIDA BARATA!")

print (f"\n total de corridas caras: {corridas_caras}")
print (f"\n total de corridas baratas: {corridas_baratas}")