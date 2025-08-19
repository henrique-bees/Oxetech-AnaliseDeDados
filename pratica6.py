while True:
    numero = int(input("Digite um número: "))
    for i in range(numero, -1, -2):
        print(i)

    if numero == 0:
        break 