
print("Introduza o preço base do artigo: ")
preco_b = float(input())


if preco_b <= 20:
    preco_f = preco_b
elif 20 < preco_b <= 50:
    preco_f = preco_b - preco_b * 0.05
else:
    preco_f = preco_b - preco_b * 0.10

print("O preço final é : ", preco_f)
