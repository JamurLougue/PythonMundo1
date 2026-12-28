n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1 + n2)/2
print('a sua media foi {:.1f}'.format(m))
if m >=6:
    print('A sua media está boa! Parabéns')
else:
    print('A sua media está ruim! Estude mais')