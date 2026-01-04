"""5. Ordenação de Lista de Tuplas
Enunciado:
Dada uma lista de tuplas, cada tupla contendo dois elementos, ordene a lista pelo segundo elemento de cada tupla utilizando a função sorted com uma função lambda como chave.
Dica:

A função lambda deverá extrair o segundo elemento (índice 1) de cada tupla."""
lista = list((tuple((10,1)), tuple((3,4))))
print(sorted(lista, key=lambda pos: pos[1]))