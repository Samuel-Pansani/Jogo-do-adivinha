# Importando pacotes
import random

# Boas-vindas
print('=' * 30 + '\nBem vindo ao jogo do adivinha!\nNele você terá que definir um intervalo e adivinhar qual é o número escolhido aleatoriamente.\nVocê quem define o número de tentativas.\nLegal né? Vamos começar!')
# Definindo limites
numero_minimo = int(input('\nQual o numero mínimo do intervalo? '))
numero_maximo = int(input('\nQual o numero máximo do intervalo? '))

# Definindo número de tentativas
numero_tentativas = int(input('\nQuantas tentativas para acertar? '))

# Escolhendo número aleatório em um delimitado intervalo
numero_sorteado = random.randint(numero_minimo, numero_maximo)

# Loop com base no número de tentativas
for i in range(numero_tentativas):
    # Solicitação de um chute
    print('-' * 40)
    try:
        tentativa = int(input(f'Digite um número entre {numero_minimo} e {numero_maximo}: '))
    except ValueError:
        print('Digite apenas números!')

    # Validação de entrada
    while tentativa < numero_minimo or tentativa > numero_maximo:
        print(f'\nTentativa não esta dentro dos valores delimitados: {numero_minimo} - {numero_maximo}')
        tentativa = int(input('\nDigite um número dentre os valores citados: '))

    # Resultado à tentativa
    if tentativa == numero_sorteado:
        print('\nParabens! Você acertou o número!')
        break
    else:
        print('\nResposta errada!')
        print(f'\nVocê tem {numero_tentativas - (i + 1)} tentativas')

# Mesagem caso o jogador perca o jogo
if tentativa != numero_sorteado:
   print(f'\nNão foi dessa vez... O número escolhido era {numero_sorteado}')