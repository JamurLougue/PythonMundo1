velocidade = int(input('Qual a velocidade do carro: '))
if velocidade > 80:
    print('Sua velocidade está a cima do do permitido!')
    print('A sua multa é de R$ {} !!'.format((velocidade - 80)*7))
else:
    print('Sua velocidade está no limite permitido!')
print('tenha um bom dia! Dirija com segurança!')