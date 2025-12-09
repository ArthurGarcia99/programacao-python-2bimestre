def cdb(valor, anos, porcentagem = 0.14):
    total = valor
    for i in range(anos):
        rentabilidade = (valor * porcentagem) - (valor * 0.15)
        total = valor + rentabilidade
        print("Ano ", i, ": ", rentabilidade)
    print("Total: ", total)

investimento = int(input("Qual valor deseja investir: "))
tempo = int(input("Por quantos anos deseja investir: (5, 10 ou 20)"))

cdb(investimento,tempo)