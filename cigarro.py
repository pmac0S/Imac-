cigarro = int(input("Quantos cigarros você fuma por dia? "))
ano = int(input("A quantos anos você fuma? "))

minutos_perdidos = cigarro * 365 * ano * 10
horas_perdidas = minutos_perdidos / 60
dias_perdidos = horas_perdidas / 24

print (f"Dias de vida perdidos: {dias_perdidos:.0f}")
