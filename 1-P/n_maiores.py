print("Introduza o primeiro número: ")
n1 = float(input())
print("Introduza o segundo número: ")
n2 = float(input())

if n1 > n2:
    print("O número", n1, " é maior que o número" , n2)
elif n1 == n2:
    print("O número", n1, " é igual ao número ", n2)
else:
    print("O número", n1, " é menor que o número ", n2)
