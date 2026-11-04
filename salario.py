#atividade da aula 6, avaliar os salários:
#gostei!
ano = int(input("Digite a quantos anos você está na empresa: "))
salario = float(input("Digite o seu salário: "))
reajuste = input("Você deseja o reajuste? (sim  ou não): ")

if ano >= 10 and reajuste == "sim":
    print (f"reajuste de 30%: R$ {salario + (salario * 0.30): .2f}")
elif ano >= 5 and reajuste == "sim":
    print (f"Reajuste de 20%: R$ {salario + (salario * 0.20): .2f}")
elif ano < 5 and reajuste == "sim":
    print (f"Reajuste de 10%: R$ {salario + (salario * 0.10): .2f}") 
else:
    print ("Sem reajuste!")

#PODE SER FEITO DESSA FORMA TAMBÉM:
ano_atual = 2026

# Entrada de dados
ano_admissao = int(input("Digite o ano de admissão: "))
salario_atual = float(input("Digite o salário atual: R$ "))
ano_ultimo_reajuste = int(input("Digite o ano do último reajuste salarial: "))

# Verifica se o funcionário está apto
tempo_sem_aumento = ano_atual - ano_ultimo_reajuste
tempo_empresa = ano_atual - ano_admissao

if tempo_sem_aumento >= 2:

    if tempo_empresa > 10:
        percentual = 0.30
    elif tempo_empresa >= 5:
        percentual = 0.20
    else:
        percentual = 0.10

    novo_salario = salario_atual * (1 + percentual)  

    print("Funcionário apto ao reajuste!")
    print(f"Percentual de aumento: {percentual * 100:.0f}%")
    print(f"Novo salário: R$ {novo_salario:.2f}")

else:
    print("Funcionário não está apto ao reajuste salarial coletivo.")