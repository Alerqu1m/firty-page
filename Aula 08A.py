s = 0
for c in range(0, 4):
    n = int(input('Digite um valor: '))
    s += n
print('O somatorio de todos os valores foi {}'.format(s))

from math import sqrt
num = int(input('Digite um número: '))
raiz = sqrt(num)
print('A raiz de {} é igual a {:.2f}'.format(num, raiz))
frase = 'Curso em Video Python'
print(frase[::2])
print(frase[1::2])
print(frase[2::2])
tempo = int(input('\033[36mQuartos anos tem seu carro?\033[m'))
if tempo <= 3:
    print('\033[1;32mCarro novo\033[m')
else:
    print('\033[1;31mCarro Velho\033[m')
print('\033[4;30;43m--Fim--\033[m')

r = 's'
while r == 's':
    n = int(input('Digite um valor: '))
    r= str(input('Quer continuar? [S/N]')).upper()
print('Fim')