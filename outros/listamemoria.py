a = [9,8,7]
print(a)
b = a
print(b)

b.append(333)
print(b)
print(a, "\n")

del a[1]
print(a)
print(b, "\n")

"""
Mesmo alterando uma das variaveis, como possuem o mesmo endereço de memoria, a outra tambem se altera.
ja para fazer uma copia para nao se alterar faça isso:
"""

c = a[:]
c.append(444)
print(c)
print(a)

#Endereços de memoria
print("\n")
print(id(a))
print(id(b))
print(id(c))
print("\n")
#verificar se um elemento consta na lista
if 7 in c:
    print("7 esta na lista")

print("\n")
#Inserir elemento na posicao que deseja, append sempre no final, com o insert se escolhe a posicao desejada...
print(c)
c.append(55)
print(c)
c.insert(0, 99)
print(c)