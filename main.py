alunos = []

def menu_cadastro():
    print("----- CADASTRO DE ALUNOS -----")
    print("1 - Adicionar aluno")
    print("2 - Ver alunos")
    print("3 - Remover ultimo aluno")
    print("4 - Sair")
    print("------------------------------")

def adicionar_aluno(name):
    alunos.append(name)

def mostrar_aluno():
    if len(alunos) == 0:
        print("----- Lista de Alunos -----")
        print("Não tem alunos na lista")
        print("---------------------------")
    else:
        print("----- Lista de Alunos -----")
        for names in alunos:
            print(names)
        print("---------------------------")

def remover_aluno():
    alunos.pop()

menu = True
while menu == True:
    menu_cadastro()
    decision = int(input())
    if decision == 1:
        name = input("Digite o nome do aluno: ")
        adicionar_aluno(name)
    elif decision == 2:
        mostrar_aluno()
    elif decision == 3:
        remover_aluno()
    else:
        break

print("Saindo...")