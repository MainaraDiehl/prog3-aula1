# Parte 3: comandos de repetição
# Laço de repetição for
# for i in range(1, 101, 4):
  #  print(i)

  # Laço de repetição
'''
i = 1
while i <= 10:
    print(f'{i} X 5 = {i * 5}')
    i+=1
'''

segredos = 5
erros = 0
while True:
    chute = input('De o seu palpite:')
    if chute == segredos:
        print('voce acertou')
        break
    else:
        erros += 1
        print(f'voce errou {erros}')