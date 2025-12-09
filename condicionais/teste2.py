
#   exemplo de if simples (o python não usa chaves, usa indentação)
x = int(input("Digite um número: "))
if x > 0:
    print("Positivo")
print("Fim")

#  exemplo resto de divisão
x = int(input("Digite um número: "))
if x % 2 == 0:
    print("O valor", x, "é par")
print("Fim")

#   exercicio 1
nota1 = int(input("Digite a nota: "))
if nota1 >= 30 and nota1 < 60:
    print("O aluno devera fazer a sub")

#   exemplo else
x = int(input("Digite um número inteiro : "))
if x % 2 == 0:
    print("O valor", x , "é par")
else:
    print("O valor", x , "é impar")
print("Fim")

# exemplo alinhamento de if
x = int(input("Digite um valor inteiro: "))
if x == 0:
    print("O valor",x,"é igual a zero!")
else:
    if x > 0:
        print("O valor",x,"é positivo")
    else:
        print("O valor",x,"é negativo")

print("Fim do programa")

# exemplo comando elif = else if

x = int(input("Digite um valor inteiro: "))
if x == 0:
    print("O valor",x,"é igual a zero")
elif x > 0:
    print("O valor",x,"é positivo")
else:
    print("O valor",x,"é negativo")

print("Fim do programa")