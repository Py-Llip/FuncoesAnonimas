# **Funções Anônimas** 
### Conceito:
Funções `lambda` são uma ferramenta poderosa na programação Python,
que permite a criação de funções anônimas, ou seja, sem necessidade de dar um nome para elas.
---
### Utilidade:
Elas são úteis quando precisamos de uma função simples,
que será utilizada apenas uma vez e não precisa ser reutilizada em outro lugar do código.
---
## Criação:
Uma função `lambda` é criada usando a palavra-chave lambda, seguida de um ou mais argumentos, e uma expressão:

- **argumentos**: são os dados de entrada que esta função irá receber
- **expressão**: é o código que será executado quando a função lambda for chamada.
#### Sintaxe Básica:
```python
lambda {argumentos}: {expressão}
```
###### Exemplo:
```python
soma = lambda x, y: x + y
print(soma(2, 3))
# Chamando diretamente
print((lambda x, y: x + y)(2, 3))
```
---
## Funções lambda: `map`, `filter` e `reduce`
### map:
```python
lista = [1, 2, 3, 4]

print(list(map(lambda x: x ** 2, lista)))
```
### filter:
```python
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(list(filter(lambda x: x % 2 == 0, lista)))
```
### reduce:
```python
from functools import reduce

lista = [1, 2, 3, 4, 5]

print(reduce(lambda x, y: x + y, lista))

```


