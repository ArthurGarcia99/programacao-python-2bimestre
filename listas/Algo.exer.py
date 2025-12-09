from collections import Counter

def acharmoda(vetor):
    contagem = Counter(vetor)
    mais_frequente = contagem.most_common()
    maior = mais_frequente[0][1]

    modas = [num for num, freq in mais_frequente if freq == maior]

    if len(modas) == 1:
        return modas[0]
    else:
        return None


tamanhovetor = int(input("Qual o tamanho do vetor que deseja preencher? "))
vetor = []

for i in range(tamanhovetor):
    numero = int(input(f"Qual número deseja atribuir à posição {i} do vetor? "))
    while True:
        if numero <= 0:
            print("O número deve ser positivo. Tente novamente.")
            numero = int(input(f"Qual número deseja atribuir à posição {i} do vetor? "))
        else:
            break
    vetor.append(numero)

moda = acharmoda(vetor)
if moda is None:
    print("Não existe Moda.")
else:
    print(f"A moda é {moda}")