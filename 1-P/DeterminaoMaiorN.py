print("Introduza a quantidade de listas que você quer")
print("Quantidade: ")
quantidade = int(input())

numeros = []

for i in range(quantidade):
    print("Introduza o número:", i + 1 )
    numero = int(input())
    numeros.append(numero)

print("A lista dos números inseridos é:", numeros)
print("O maior falor e é:", max(numeros))
print("O menor falor é:", min(numeros))