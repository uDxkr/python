print("Introduza a quantidade de listas que você quer")
print("Quantidade: ")
quantidade = int(input())

numeros = []

for i in range(quantidade):
    print("Introduza o número:", i + 1 )
    numero = int(input())
    numeros.append(numero)

media = sum(numeros) / quantidade

print("A lista dos números inseridos é:", numeros)
print("A média dos números é:", media)
