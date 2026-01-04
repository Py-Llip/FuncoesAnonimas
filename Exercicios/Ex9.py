"""9. Ordenando Palavras por Comprimento
Enunciado:
Dada uma lista de palavras, utilize a função sorted() com uma função lambda para ordenar a lista pela quantidade de caracteres de cada palavra.
Dica:

A função lambda deve retornar o tamanho da palavra (utilize a função len())."""
print(sorted(['Opa', 'Tudo', 'Bem'], key=lambda n: len(n)))