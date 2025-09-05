import numpy as np

arreglo = np.array([1, 2, 3, 4, 5])

print(arreglo)

elemento1 = arreglo[0]
elemento2 = arreglo[1]
elemento3 = arreglo[2]
elemento4 = arreglo[3]
elemento5 = arreglo[4]

print(f"El primer elemento del arreglo es {elemento1}.")
print(f"El primer elemento del arreglo es {elemento2}.")
print(f"El primer elemento del arreglo es {elemento3}.")
print(f"El primer elemento del arreglo es {elemento4}.")
print(f"El primer elemento del arreglo es {elemento5}.")

porcion_arreglo = arreglo[-2:]
print(porcion_arreglo)

# 1.Agregar y eliminar elementos
arreglo = np.append(arreglo, 6)
print(arreglo)

arreglo = np.array([1, 2, 3, 4, 5])
print(arreglo)

arreglo = np.delete(arreglo, 1)
print(arreglo)

arreglo = np.array([1, 2, 3, 4, 5])

# 2.Cálculo de la suma
suma = arreglo.sum()
print(f"La suma de los elementos del arreglo es {suma}.")

# 3.Cálculo del promedio
promedio = arreglo.mean()
print(f"El promedio de los elementos del arreglo es {promedio}.")

# 4.Cálculo del valor máximo y mínimo
maximo = arreglo.max()
print(f"El valor máximo del arreglo es {maximo}.")

minimo = arreglo.min()
print(f"El valor mínimo del arreglo es {minimo}.")

# 5.Concatenación de arreglos
arreglo1 = np.array([1, 2, 3, 4])
arreglo2 = np.array([5, 6, 7, 8]) 

arreglo_concat = np.concatenate((arreglo1, arreglo2))
print(arreglo_concat)

# 6.Matrices
matriz = np.array([[1, 2, 3], [4, 5, 6]])
print(matriz)

mat_1 = np.array([[1, 2], [3, 4]])
print("Matriz 1:")
print(mat_1)

mat_2 = np.array([[5, 6], [7, 8]])
print("\nMatriz 2:")
print(mat_2)

# 7.Suma Termino a Termino
suma_matrices = mat_1 + mat_2
print("\nSuma de matrices:")
print(suma_matrices)

# 8.Multiplicación Termino a Termino
producto_matrices = mat_1 * mat_2
print("\nProducto de matrices (Termino a Termino):")
print(producto_matrices)

# 9.Multiplicación matricial
mat_1_por_mat_2 = mat_1.dot(mat_2)
print("\nMultiplicación matricial (dot product):")
print(mat_1_por_mat_2)

# 10.Matriz traspuesta
trans_matriz = mat_1.transpose()
print("\nMatriz traspuesta de Matriz 1:")
print(trans_matriz)