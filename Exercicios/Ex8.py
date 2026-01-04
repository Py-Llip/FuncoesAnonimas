"""8. Multiplicação Acumulada com reduce
Enunciado:
Utilize a função reduce() (do módulo functools) junto com uma função lambda para calcular o produto (multiplicação acumulada) de todos os elementos de uma lista.
Dica:

A lambda deverá receber dois parâmetros (acumulador e elemento atual) e retornar o produto deles."""
from functools import reduce
print(reduce(lambda n1, n2: n1 * n2, [1,2,3,4,5]))