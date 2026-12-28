import random
from time import sleep
n = int(input('Vou pensar em um numero entre 0 e 5 tente adivinhar: '))
n2 = random.randint(0,5)
print('PROCESSANDO...')
sleep(2)
if n == n2:
    print('Você Ganhou! O número escolhido foi igual! Parabéns!')
else:
    print('Você Perdeu! O número escolhido pelo computador foi {} e você escolheu {}'.format(n2,n))


