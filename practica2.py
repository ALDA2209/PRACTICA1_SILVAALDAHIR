import numpy as np

# 1) Matriz 5x5 con 1..25
m_5x5 = np.arange(1, 26).reshape(5, 5)
print("1)\n", m_5x5)

# 2) Suma por fila (3x3)
m_3x3 = np.arange(1, 10).reshape(3, 3)
suma_filas = m_3x3.sum(axis=1)
print("\n2) Suma filas:\n", suma_filas)

# 3) Suma por columna (3x3)
suma_cols = m_3x3.sum(axis=0)
print("\n3) Suma columnas:\n", suma_cols)

# 4) Producto matricial (3x3)
A = np.array([[1,2,3],[4,5,6],[7,8,9]])
B = np.array([[9,8,7],[6,5,4],[3,2,1]])
prod = A @ B          # igual a np.dot(A,B)
print("\n4) Producto matricial A@B:\n", prod)

# 5) Traza (4x4)
m_4x4 = np.arange(1, 17).reshape(4, 4)
traza = np.trace(m_4x4)
print("\n5) Traza 4x4:", traza)

# 6) Máximo y mínimo (6x6)
m_6x6 = np.arange(1, 37).reshape(6, 6)
mx, mn = m_6x6.max(), m_6x6.min()
print("\n6) Max:", mx, " Min:", mn)

# 7) Reemplazar negativos por 0
m_neg = np.array([[1,-2,3],[-4,5,-6]])
m_neg_clamped = np.where(m_neg < 0, 0, m_neg)
print("\n7) Negativos -> 0:\n", m_neg_clamped)

# 8) 4x4 aleatoria y ordenar por filas (semilla para reproducible)
rng = np.random.default_rng(0)
m_rand = rng.integers(0, 100, size=(4,4))
m_sorted_rows = np.sort(m_rand, axis=1)
print("\n8) Aleatoria:\n", m_rand)
print("   Ordenada por filas:\n", m_sorted_rows)

# 9) Elementos > 5 en 3x3
m3 = np.array([[1,6,3],[7,2,9],[4,5,8]])
mask = m3 > 5
mayores_5 = m3[mask]
print("\n9) >5 (valores):", mayores_5)
print("   Máscara booleana:\n", mask)

# 10) Matriz diagonal con [10,20,30,40]
diag = np.diag([10,20,30,40])
print("\n10) Diagonal:\n", diag)


