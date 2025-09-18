casa = float(input("qual o valor da casa?: "))
salario = float(input("qual o seu salario?: "))
anos = int(input("em quantos anos voce quer pagar?: "))
prestação = casa / (anos * 12)
minimo = salario * 30 / 100
print("para pagar {} em {} ".format(casa, anos))
print("prestaçoa {}".format(prestação))
if prestação <= minimo:
    print('prabnens')
else:
    print("negado")