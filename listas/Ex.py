quantidade = []
valor = []

for i in range(5):
    x = int(input("Qual a quantidade? "))
    y = int(input("Qual o valor do produto? "))
    quantidade.append(x)
    valor.append(y)

total = []
for i in range(5):
    j = quantidade[i] * valor[i]
    total.append(j)

for i in range(5):
    print(f"Quantidade: {quantidade[i]} Valor: {valor[i]} Total: {total[i]}")

maior = 0
qntmaior = 0
for i in range(5):
    if(valor[i] > maior):
        qntmaior = quantidade[i]

print(f"Quantidade do produto de maior valor: {qntmaior}")

soma = 0
for i in range(5):
    soma+= total[i]

print(f"Soma total de cada produto: {soma}")