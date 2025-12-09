# compras = ["milho", "pipoca", "refri", "feijao"]

# for n in range(len(compras)):
#    print(n+1, compras[n])

N = 5
notas = []

for i in range(N):
    x = int(input(("Nota do aluno? ")))
    notas.append(x)

media = 0
for n1 in notas:
    media+= n1
media = media / N

for n1 in notas:
    if n1 > media:
        print("Aprovado: ", n1)
