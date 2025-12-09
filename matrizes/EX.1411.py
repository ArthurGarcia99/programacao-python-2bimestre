def soma(matriz):
    somaE = 0
    for l in range(len(matriz)):
        for c in range(len(matriz)):
            somaE += matriz[l][c]
    return somaE

def mulpar(matriz):
    for l in range(len(matriz)):
        for c in range(len(matriz)):
            if(matriz[l][c] % 2 == 0):
                matriz[l][c] = matriz[l][c] * 3

matriz = []
for l in range(6):
    linha = []
    for c in range(6):
        valor = int(input(f"Qual numero deseja inserir em [{l}][{c}]: "))
        linha.append(valor)

    matriz.append(linha)

resultado = soma(matriz)

mulpar(matriz)

print(f"A soma de toda matriz é {resultado}")

for i in matriz:
    print(i)

