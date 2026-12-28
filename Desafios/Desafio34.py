salario = float(input('Qual o seu salario: R$'))
if salario >= 1250:
    novo_salario = salario * 1.10
    print('Quem ganhava R${:.2f}, passa a ganhar R${:.2f} agora.'.format(salario, novo_salario))
else:
    novo_salario = salario * 1.15
    print('Quem ganhava R${:.2f}, passa a ganhar R${:.2f} agora.'.format(salario, novo_salario))