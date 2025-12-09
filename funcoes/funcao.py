def imprimacompras():
    compras = ["Miojo","Ovo","Leite","Pão"]
    print("Lista de compras")
    for item in compras:
        print("Produto: ", item)

imprimacompras()

def reajuste(salario, juros = 0.25):
    return salario + salario * juros

print("Reajuste: ",reajuste(100))
print("Reajuste: ",reajuste(100,0.10))

def maior(x,y):
    if x > y:
        return x
    else:
        return y
        print("Esta mensagem não sera impressa")

x = int(input("Digite o valor de x: "))
y = int(input("Digite o valor de y: "))
z = maior(x,y)
print("O maior valor é ",z)

