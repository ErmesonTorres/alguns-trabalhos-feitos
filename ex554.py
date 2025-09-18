from time import sleep
n1 = int(input("digite um numero: "))
n2 = int(input("digite outro numero: "))
opção = 0
while opção != 5:
    print('''    [ 1 ] somar
    [ 2 ] multiplicar
    [ 3 ] maior
    [ 4 ] novos numeros
    [ 5 ] sair ''')
    opção = int(input(">>>>>> qual a sua opção?: "))
    if opção == 1:
        soma = n1 + n2
        print("a soma entre {} + {} é igual a: {} ".format(n1, n2, soma))
    elif opção == 2:
        produto = n1 * n2
        print("a multiplicação entre {} X {} é igual a {} ".format(n1, n2, produto))
    elif opção == 3:
        if n1 > n2:
            maior = n1
        else:
            maior = n2
        print("entre {} e {} o maior valor é {}".format(n1, n2, maior))
    elif opção == 4:
        print("Escreva novos numeros: ")
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite outro numero: "))
    elif opção == 5:
        print("finalizando ....")
    else:
        print("opção invalida, tente novamente.")
    print("=-=" *10)
    sleep(2)
print("fim do programa, obrigado por isso.")