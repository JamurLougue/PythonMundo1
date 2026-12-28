print('-='*15)
print('\033[7;34;40mVamos formar um triângulo!!!\033[m')
print('-='*15)
reta1 = float(input('Primeira reta: '))
reta2 = float(input('Segunda reta: '))
reta3 = float(input('Terceira reta: '))
if reta1 < reta2 + reta3 and reta2 < reta1 + reta3 and reta3 < reta1 + reta2:
    print('As medidas formam um triango!')
else:
    print('As medidas não formam um triango!')
