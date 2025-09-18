print("{:=^40}".format(" MERCADINHO DO TORRES "))
preço = float(input("preço das compras: "))
print(''' formas de pagamento 
[ 1 ] á vista no dinheiro/pix
[ 2 ] cartão a vista
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão de credito ''')
opção = int(input("qual é a opção desejada? "))
if opção == 1:
    total = preço - (preço * 10 / 100)
elif opção == 2:
    total = preço - (preço * 5 / 100)
elif opção == 3:
    total = preço
    parcela = total / 2
    print("sua compra sera parcelada em 2x de {:.2f} sem juros".format(parcela))
elif opção == 4:
    total = preço + (preço * 20 / 100)
    totalparc = int(input("quantas parcelas?: "))
    parcela = total / totalparc
    print("suas compras sera parcelada em {}x de {:.2f} com juros ".format(totalparc, parcela))
else:
    total = preço
    print("opção invalida de pagamento, tente novamente")
print("sua compra de {:.2f} vai custar R${:.2f} no final".format(preço, total))
