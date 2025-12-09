
n = int(input("Digite quantos numeros:"))
t = n
numerototal = 0
media = 0

while n != 0:
    numero = int(input("Digite o numero:"))
    numerototal = numerototal + numero
    n = n - 1

media = numerototal / t
print(media)

