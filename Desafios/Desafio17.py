import math
co = float(input('Comprimento do cateto oposto? '))
adj = float(input('Comprimento do cateto adj? '))
hi = math.hypot(co,adj)
print('A Hipotenusa vai medir {:.2f}'.format(hi))