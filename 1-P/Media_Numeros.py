soma = 0

print("Introduza a quantidade de números: ")
n = int(input())
for i in range(1, n + 1):
    print("Digite o número:", i)
    numero = float(input())
    soma += numero
media = soma / n
print("A média é:", media)
