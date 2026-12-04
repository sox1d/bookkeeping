from decimal import Decimal, getcontext

n = abs(int(input('Укажите точность(целое положительное число):\n')))

getcontext().prec = abs(n)

print(Decimal(1).next_plus() - Decimal(1))
print(f'10^-{n - 1}')
