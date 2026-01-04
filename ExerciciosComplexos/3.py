"""Exercício 3: Função anônima com reduce
Use a função reduce do módulo functools para calcular o fatorial de um número n usando uma função anônima.
 Lembre-se de que o fatorial de um número n é o produto de todos os números inteiros de 1 até n.
from functools import reduce

n = 5  # Calcule o fatorial de 5 usando reduce e uma função anônima"""
from functools import reduce
n = 5
#print(reduce(lambda a, n: a * n, (lambda v: [valor for valor in range(1, v+1)])(n)))
print(reduce(lambda a, n: a * n, range(1, n+1)))