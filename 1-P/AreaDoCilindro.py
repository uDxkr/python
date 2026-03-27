PI = 3.1416

print("Introduza o raio da base do cilindro: ")
raio = float(input())
print("Introduza a altura do cilindro: ")
altura = float(input())

area_base = PI * raio * raio
area_lateral = 2 * PI * raio * altura
area_total = area_lateral + 2 * area_base

print("A área total do cilindro é:", area_total)
