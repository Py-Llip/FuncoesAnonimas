"""Exercício 2: Função anônima com map
Crie uma lista de strings que representam números, e use uma função anônima junto com map para converter essas strings para inteiros,

strings = ["1", "4", "7", "10"]
# Use a função map e uma função anônima para converter as strings em inteiros e calcular o quadrado"""
strings = ["1", "4", "7", "10"]
converter = list(map(lambda s: int(s), strings))
print(isinstance(converter[2], int))

