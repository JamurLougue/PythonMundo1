import math
num = float(input('Digite o seu ângulo para calcular o seno, cosseno e tangente deste angulo: '))
seno = math.sin(math.radians(num))
cosseno = math.cos(math.radians(num))
tangente = math.tan(math.radians(num))
print('Seu angulo {} o seno é: {} cosseno é: {} e a sua tangente é: {}'.format(num,seno,cosseno,tangente))