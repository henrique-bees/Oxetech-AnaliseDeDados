nome = input("Qual seu nome? ").strip()
idade = input("Qual a sua idade? ").strip()

print("Olá ", nome, "! Você tem ", idade, " anos. Bem-vindo(a)")
print(f"Olá, {nome}! Você tem {idade} anos. Bem vindo(a)!")
print("Olá, {}! Você tem {} anos. Bem vindo(a)!".format(nome, idade))
