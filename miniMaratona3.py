# Henrique de Moraes, Adilson Santos

def contar():
    cont = 1 
    while cont <= 10:
        print(cont)
        cont += 1

"""def menu():
    while True:
        x = int(input("desejar parar o código? digite 0: "))
        if x == 0:
            break """

def menu():
    cont = ""
    while cont != "0":
        cont = input("desejar parar o código? digite 0: ")

def validarSenha():
    tentativas = 0
    senha = input("Configure a senha: ")
    while tentativas < 3:
        tentativa = input("Digite a senha: ")
        if tentativa != senha:
            tentativas += 1
            print("Senha incorreta!")
        else:
            print("Senha correta!")
            break
        """if cont == 2:
            print("Você só tem mais uma chance!")
        elif cont == 3:
            print("Suas chances acabaram!")"""
        match tentativas:
            case 2:
                print("Você só tem mais uma chance!")
            case 3:
                print("Suas chances acabaram!")


validarSenha()
#menu()
#contar()

 