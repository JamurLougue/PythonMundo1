import random
from time import sleep
print('=-'*20)
print('Bem vindo ao Jogo Pedra Papel e tesoura. ')
print('=-'*20)
escolha = str(input('Para começar escolha Pedra, Papel ou tesoura! ')).strip().capitalize()
print('Aguarde...')
sleep(3)
lista = ['Pedra','Papel','Tesoura']
computador = random.choice(lista)

if escolha not in lista:
    print('Opção inválida! {} não faz parte do jogo. Tente Pedra, Papel ou Tesoura.'.format(escolha))

elif escolha == computador:
    print('Empate! Ambos escolheram {}.'.format(escolha))

elif (escolha == 'Pedra' and computador == 'Tesoura') or \
     (escolha == 'Papel' and computador == 'Pedra') or \
     (escolha == 'Tesoura' and computador == 'Papel'):
    print('Você ganhou!!! {} ganha de {}.'.format(escolha,computador))

else:
    print('Você perdeu!!! {} ganha de {}.'.format(computador,escolha))
  