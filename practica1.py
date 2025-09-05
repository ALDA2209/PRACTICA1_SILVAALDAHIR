import numpy as np

# 1. Matriz identidad de 4x4
identidad = np.eye(4)
print("Matriz identidad 4x4:\n", identidad)

# 2. Matriz 3x3 con números enteros del 1 al 9
matriz_1a9 = np.arange(1, 10).reshape(3, 3)
print("\nMatriz 3x3 con 1 al 9:\n", matriz_1a9)

# 3. Convertir lista de listas a arreglo NumPy
lista = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
arreglo = np.array(lista)
print("\nLista convertida en arreglo:\n", arreglo)

# 4. Forma (shape) y número de dimensiones (ndim) de una matriz 2x5
matriz_2x5 = np.zeros((2, 5))
print("\nForma:", matriz_2x5.shape)
print("Dimensiones:", matriz_2x5.ndim)

# 5. Extraer la segunda fila de una matriz 4x4
matriz_4x4 = np.arange(1, 17).reshape(4, 4)
print("\nMatriz 4x4:\n", matriz_4x4)
print("Segunda fila:", matriz_4x4[1])

# 6. Extraer la tercera columna de una matriz 5x5
matriz_5x5 = np.arange(1, 26).reshape(5, 5)
print("\nMatriz 5x5:\n", matriz_5x5)
print("Tercera columna:", matriz_5x5[:, 2])

# 7. Transponer una matriz 2x3
matriz_2x3 = np.array([[1, 2, 3], [4, 5, 6]])
print("\nMatriz 2x3:\n", matriz_2x3)
print("Transpuesta:\n", matriz_2x3.T)

# 8. Matriz 3x3 de ceros y diagonal en unos
matriz_diag = np.zeros((3, 3))
np.fill_diagonal(matriz_diag, 1)
print("\nMatriz 3x3 con diagonal en 1:\n", matriz_diag)

# 9. Matriz 3x3 con números aleatorios entre 0 y 10
aleatoria = np.random.randint(0, 11, (3, 3))
print("\nMatriz aleatoria 3x3 entre 0 y 10:\n", aleatoria)

# 10. Suma de todos los elementos de una matriz 4x4
matriz_4x4_b = np.arange(1, 17).reshape(4, 4)
print("\nMatriz 4x4:\n", matriz_4x4_b)
print("Suma de elementos:", matriz_4x4_b.sum())
