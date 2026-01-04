"""7. Quadrado de Cada Número em uma Lista
Enunciado:
Use a função map() e uma função lambda para criar uma nova lista contendo o quadrado de cada número presente em uma lista inicial.
Dica:

A função lambda deve receber um número e retornar seu quadrado."""
print(list(map(lambda n: n ** 2, [1,2,3,4,5])))