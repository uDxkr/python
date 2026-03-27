ch = input("Insira o caractere que deseja contar: ")
cx = input("Digite a cadeia de caracteres: ")

if len(ch) != 1:
    print("Erro: Por favor, insira exatamente UM único caractere.")
else:
    occorencias = cx.count(ch)
    print(f"O caractere '{ch}' aparece {occorencias} vez(es) na cadeia de caracteres")