i = 1

while i <= 20:
    while True:
        try:
            entrada = input(f"Quantas tarefas o {i}º aluno fez: ")
            
            if entrada == "":
                print("Erro: Digite um número.")
                continue
                
            tarefas = float(entrada)
            break
        except ValueError:
            print("Erro: Digite apenas números.")

    if tarefas == 0:
        nota = 0
    elif 1 <= tarefas <= 3:
        nota = 5
    elif 4 <= tarefas <= 6:
        nota = 9
    elif 7 <= tarefas <= 10:
        nota = 13
    elif 11 <= tarefas <= 15:
        nota = 17
    elif 16 <= tarefas <= 19:
        nota = 20
    else:
        nota = 20

    print(f"A nota do aluno é: {nota}")
    i += 1