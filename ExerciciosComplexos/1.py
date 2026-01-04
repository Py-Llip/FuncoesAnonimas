"""
Exercício 1: Função anônima com filter
Dado uma lista de números, use uma função anônima para filtrar os números que são múltiplos de 3 e menores que 100. Imprima os números resultantes.
numbers = [12, 25, 33, 4, 99, 60, 105, 200, 18]
# Use a função filter e uma função anônima para filtrar números múltiplos """
numbers = [12, 25, 33, 4, 99, 60, 105, 200, 18]
print(list(filter(lambda n: n % 3 == False and n < 100, numbers)))