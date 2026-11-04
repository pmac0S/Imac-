#nota de prova
nota = int(input("Digite a sua nota de prova: "))
if nota >=8 and nota <=10:
    print ("EXCELENTE NOTA!")
elif nota == 7:
    print ("BOA!")
elif nota < 7 and nota >= 5:
    print ("PODE MELHORAR!")
elif nota < 5:
    print ("PELO AMOR DE DEUS VÁ ESTUDAR!")
else:
    print ("Número inválido")

           