nomeP = input("Qual o nome do produto? ")
valorP = int(input("Qual o valor do produto? "))
quantidadeP = int(input("Qual a quantidade? "))
metodoPa = int(input("Qual a forma pagamento? (1 - a vista, 2 - a prazo) "))

valortotal = valorP * quantidadeP
valorparcerla = 0
adicional = 0
desconto = 0

if metodoPa == 2:
    parcelas = int(input("Quantidade de parcelas? "))
    if parcelas <= 5:
        liquido = valortotal + (valortotal * 0.15)
        adicional = valortotal * 0.15
        valorparcerla = liquido / parcelas
    else:
        liquido = valortotal + (valortotal * 0.20)
        adicional = valortotal * 0.20
        valorparcerla = liquido / parcelas
else:
    liquido = valortotal - (valortotal * 0.10)
    desconto = valortotal * 0.10

print("\n")
if metodoPa == 1:
    print("Total venda: ", valortotal)
    print("Desconto: ", desconto)
    print("Liquido a pagar: ", liquido)
else:
    print("Total venda: ", valortotal)
    print("Valor cada parcela: ", valorparcerla)
    print("Adicional: ", adicional)
    print("Liquido a pagar: ", liquido)



