def soma(n1, n2, n3):
    soma = n1 + n2 + n3
    return soma

numeros = []
for _ in range(3):    
    numero = float(input("digite um número:"))
    numeros.append(numero)

soma = soma(numeros[0], numeros[1], numeros[2])
print(f"a soma dos números: {numeros[0]}, {numeros[1]} e {numeros[2]} é: {soma:.2f}")