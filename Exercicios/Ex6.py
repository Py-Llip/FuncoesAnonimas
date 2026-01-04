"""6. Filtrando Números Maiores que 10
Enunciado:
Utilize a função filter() junto com uma função lambda para obter apenas os números maiores que 10 de uma lista fornecida.
Dica:

Sua lambda deverá retornar True apenas para números que satisfaçam a condição (> 10)."""
print(list(filter(lambda n: n > 10, [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])))