# Henrique de Moraes, Moises Costa

def MaiorOuIgual(n1, n2):
    if n1 == n2:
        return "Os números são iguais"
    elif n1 > n2:
        return f"{n1} é maior do que {n2}"
    else:
        return f"{n2} é maior do que {n1}"
    
#n1 = int(input("Digite um número: "))
#n2 = int(input("Digite um número: "))

#print(MaiorOuIgual(n1, n2))

def AcessoPermitido(senha):
    if senha == "1234":
        return "Acesso permitido"
    else:
        return "Senha incorreta"
    
senha = input("digite a senha: ")

print(AcessoPermitido(senha))
