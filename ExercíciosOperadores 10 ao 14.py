
#EXERCÍCIO 10
idade = int(input("Qual a sua idade?"))

diasVida = idade * 365

print(f"Seus dis de vida são aproximadamente : {diasVida}")

#EXERCÍCIO 11
base = float(input("Digite a base:"))
expoente = float(input("Digite o expoente:"))

potencia = base ** expoente

print(f"O resultado de {base} elevado á {expoente} é igual a: {potencia}")

#EXERCÍCIO 12
preco = float(input("Digite o preço:"))

str(preco)

print("O preço é R$"  + str(preco))


#EXERCÍCIO 13
raio = float(input("Digite o raio da circunferência:"))

diametro = raio * 2
area = 3.14 * diametro

print(f"A área da circunferência é: {area}")


#EXERCÍCIO 14
a = float(input("Digite o primeiro valor:"))
b = float(input("Digite o segundo valor:"))

a,b = b,a

print(f"Os valores trocados são: {a , b}")