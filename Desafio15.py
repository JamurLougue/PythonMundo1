km = float(input('Quantos KM foi percorrido durante o aluguel? '))
dias = int(input('Quantos dias o carro ficou alugado? '))
valorkm = km * 0.15
valordia = dias * 60
total = valorkm + valordia
print('O valor percorrido de {} foi de R$: {} e o valor dos {} dias alugados foi de R$: {} valor total: R${}'.format(km,dias,valorkm,valordia,total))