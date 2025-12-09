def encontraraluno(escola, numero):
    for i in escola:
        if(i["matricula"] == numero):
            return print("Aluno esta na lista.")

    print("Aluno não esta na lista.")

def mediageral(escola):
    somaM = 0
    for i in escola:
        somaM += i["média"]

    return print(somaM/5)

escola = []

for i in range(5):
    notas = []
    soma = 0
    matricula = int(input("Qual o codigo do aluno? "))
    for i in range(3):
        nota = float(input(f"Qual a {i+1} nota do aluno: "))
        soma += nota
        notas.append(nota)
    aluno = {
        "matricula": matricula,
        "notas": notas,
        "média": soma/3
    }
    escola.append(aluno)

for i in escola:
    print(i)

numero = int(input("Qual o numero da matricula do aluno que deseja encontrar? "))

encontraraluno(escola,numero)
mediageral(escola)