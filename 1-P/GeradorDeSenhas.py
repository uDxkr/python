import random

letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numeros = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
simbulos = ['!', '#', '$', '%', '&', '(', ')', '*', '+', '>', '<', '^', '~', '@', '-', '_', 'ç', 'Ç']


print("Introduza o grau de dificuldade")
print("1- Fraca, 2- Media, 3- Forte ")
senha = int(input())

print("Introduza a quantidade de caracteres que a sua senha vai ter: ")
caracteres = int(input())
password_list = []
caracteres_possiveis = []

match senha:
    case 1:
        print("Fraca")
        caracteres_possiveis = letras
    case 2:
        print("Media")
        caracteres_possiveis = letras + numeros
    case 3:
        print("Forte")
        caracteres_possiveis = letras + numeros + simbulos

for gerado in range(1, caracteres + 1):
  password_list.append(random.choice(caracteres_possiveis))
  senha_final = ''.join(password_list)

print("A senha gerada e:" , ''.join(senha_final))
