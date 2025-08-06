alunos = [] # Lista vazia no Python

print("Sistema de cadastro - V 1.0")
print("Digite o nome do aluno ")
print("ou digite fim para sair")
print("-------------------------")
while True:
    nome = input('Nome do aluno:')
    if nome == 'sair':
        break
    else:
        alunos.append(nome)
print(alunos)