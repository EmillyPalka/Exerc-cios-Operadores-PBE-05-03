#EXERCICÍO 15

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = ((nota1 * 2) + (nota2 * 3) +  (nota3 * 5) ) / (2 + 3 + 5)

print(media)

#EXERCICÍO 16
import math

x1 = float(input("Digite a coordenada x1: "))
y1 = float(input("Digite a coordenada y1: "))
x2 = float(input("Digite a coordenada x2: "))
y2 = float(input("Digite a coordenada y2: "))

ponto1 = x1, y1
ponto2 = x2, y2

distancia = math.dist(ponto1, ponto2)

print(distancia)