n1 = float(input("escreva sua nota N1 "))
n2 = float(input("escreva sua nota N2 "))
n3 = float(input("escreva sua nota N3 "))
n4 = float(input("escreva sua nota N4 "))
m = (n1 + n2 + n3 + n4)/4
if m <=6:
    print("Voce foi reprovado por media {:.2f}".format(m))
else:
    print("voce foi aprovado por media {:.2}".format(m))
