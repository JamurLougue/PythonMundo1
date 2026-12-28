distancia = float(input('Qual a distância da sua viagem? '))
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45
print('A sua viagem de {:.0f}KM vai dar R$ {:.2f} reais '.format(distancia, preco))
print('Boa viagem!')