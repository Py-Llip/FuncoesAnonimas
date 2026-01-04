"""10. Contagem de Caracteres em uma String
Enunciado:
Crie uma função lambda que receba uma string e retorne um dicionário com a contagem de cada caractere presente na string.
Dica:

Você pode utilizar a classe Counter do módulo collections para facilitar essa tarefa.
A lambda deve encapsular ou chamar a lógica que cria o dicionário de contagem."""
from collections import Counter
contar_letras = lambda l: dict(Counter(l))
print(contar_letras('banana'))