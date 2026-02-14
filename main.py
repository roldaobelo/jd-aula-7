"""
============= Exercício 1: Calcular Média de Valores em uma Lista =====================
Data uma lista de numeros, retorne a media dos valores dessa lista.
Exemplo:
numbers = [2,4,5,7] -> deve retornar 4,5
"""

# This function return the average value of the numbers of a given list
def calculate_average(numbers: list[float]) -> float:
    return (sum(numbers) / len(numbers))

numbers = [2,4,5,7,56,43]

print(f'The average is: [{calculate_average(numbers)}]')
