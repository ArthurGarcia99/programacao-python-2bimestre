aluno = ("joao da silva", 1111, 23.40)

print(aluno)

print("Acesso posicional da tupla")
print("Nome:", aluno[0])
print("Codigo: ", aluno[1])
print("Nota: ", aluno[2])

#nao permitido devido a imutabilidade da tupla
#aluno[0] = "Ana"

aluno2 = ("Maria", 222, 33.22)
alunos = aluno + aluno2
print(alunos)

dicionario = {"nome": "joao", "codigo": 10}
print(dicionario)

x = dicionario.pop("nome")
print(x)

print("\n")
a = dicionario.popitem()
print(a)
print(dicionario)

print("\n")

aluno1 = {"nome": "joao da silva",
          "curso": "computação",
          "instituicao": "facef",
          "codigo": 222}

print(aluno1)
print(aluno1["nome"])

aluno1["nome"] = "Arthur"
print(aluno1)
aluno1["disciplina"] = "logica"
print(aluno1)