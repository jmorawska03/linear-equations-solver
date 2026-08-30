# My index 198209
import numpy as np

def sets_of_equations(N, a1, a2, a3):
    f = 8
    A = np.zeros((N, N))
    b =  np.zeros((N, 1))
    for i in range(N):
        b[i, 0] = np.sin(i * (f + 1))

    for i in range(N):
        for j in range(N):
            if j == i:
                A[i, j] = a1
            if j == i + 1 or j == i - 1:
                A[i, j] = a2
            if j == i + 2 or j == i - 2:
                A[i, j] = a3
    return A, b





