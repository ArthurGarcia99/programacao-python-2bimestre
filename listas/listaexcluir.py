numeros = [1,2,3,4,5]
sublista = []

for n in numeros:
    if n < 4:
        sublista.append(n)

print(sublista)

listab = [n for n in numeros if n < 4]
print(listab)
