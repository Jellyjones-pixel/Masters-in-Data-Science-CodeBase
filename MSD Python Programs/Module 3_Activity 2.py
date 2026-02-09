"""John Mbithi Mutave Assignment"""
"""lu_decomposition"""
"""ADM ST61/57361/2025"""
import numpy as np

def lu_decomposition(A):
    """Perform LU Decomposition of A = LU (Doolittle's method)"""
    n = len(A)
    L = np.zeros((n, n))
    U = np.zeros((n, n))

    for i in range(n):
        # Upper triangular matrix U
        for j in range(i, n):
            U[i][j] = A[i][j] - sum(L[i][k] * U[k][j] for k in range(i))

        # Lower triangular matrix L
        L[i][i] = 1  # Diagonal elements are 1
        for j in range(i + 1, n):
            L[j][i] = (A[j][i] - sum(L[j][k] * U[k][i] for k in range(i))) / U[i][i]

    return L, U

def forward_substitution(L, b):
    """Solve Ly = b using forward substitution"""
    n = len(b)
    y = np.zeros(n)

    for i in range(n):
        y[i] = b[i] - sum(L[i][j] * y[j] for j in range(i))

    return y

def backward_substitution(U, y):
    """Solve Ux = y using backward substitution"""
    n = len(y)
    x = np.zeros(n)

    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(U[i][j] * x[j] for j in range(i + 1, n))) / U[i][i]

    return x

def solve_system(A, b):
    """Solve the system Ax = b using LU Decomposition"""
    L, U = lu_decomposition(A)
    y = forward_substitution(L, b)
    x = backward_substitution(U, y)
    return x

# Example
A = np.array([[2, 1, 1],
              [1, 3, 2],
              [1, 2, 2]], dtype=float)

b = np.array([4, 5, 6], dtype=float)

# Solve the system
x = solve_system(A, b)

print("Solution to the system is:", x)
