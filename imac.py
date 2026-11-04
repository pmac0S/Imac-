#REPETINDO A LÓGICA DA QUESTÃO DA CONNCENSIONÁRIO SO QUE AGORA USANDO MEU IMAC
#tenho um imac de 2015 e quero saber quanto ele valo hoje em 2026, vamor usar uma taxa de depreciação ano de 20%
imac = float(input("Digite o valor do imac no momento da compra (R$): "))
taxa = 20 / 100 


#VOCÊ PERCEBE QUE VOCÊ REPETIU UMA CONTA VÁRIAS VEZES (10 VEZES), EXISTE UMA FORMA MAIS FÁCIL DE FAZER ISSO, SEM USAR MUITAS LINHAS
#usa a estrutura de repetição for i in range 
ano1 = imac - (imac * taxa)
ano2 = ano1 - (ano1 * taxa)
ano3 = ano2 - (ano2 * taxa)
ano4 = ano3 - (ano3 * taxa)
ano5 = ano4 - (ano4 * taxa)
ano6 = ano5 - (ano5 * taxa)
ano7 = ano6 - (ano6 * taxa)
ano8 = ano7 - (ano7 * taxa)
ano9 = ano8 - (ano8 * taxa)
ano10 = ano9 - (ano9 * taxa)
ano11 = ano10 - (ano10 * taxa)

print (f"O valor do imac no ano da compra foi de: {imac:.3f}")
print (f"O valor atual do imac (2026) é de: {ano11:.3f}")