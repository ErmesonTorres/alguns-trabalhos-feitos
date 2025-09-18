import random
n1 = (input("nome da primeira pessoa: "))
n2 = (input("nome da segunda pessoa: "))
n3 = (input("nome da terceira pessoa: "))
n4 = (input("nome da quarta pessoa: "))
lista = [n1, n2, n3, n4]
random.shuffle(lista)
print("os nomes sorteados por ordem sera: ")
print(lista)