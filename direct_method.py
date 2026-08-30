import numpy as np
import time
from equations import sets_of_equations

def direct_method(N, a1, a2, a3):
    A, b = sets_of_equations(N, a1, a2, a3)
    L = np.identity(N)
    U = np.zeros((N, N))

    tic = time.time()
    # Doolittle method of factorization LU
    for i in range(N):
        for j in range(i, N):
            U[i, j] = A[i, j] - sum(L[i, k] * U[k, j] for k in range(i))
        for j in range(i + 1, N):
             L[j, i] = (A[j, i] - sum(L[j, k] * U[k, i] for k in range(i))) / U[i, i]

    y = np.linalg.solve(L, b)
    x = np.linalg.solve(U, y)
    residuum_norm = np.linalg.norm(A @ x - b)
    toc = time.time()
    algorithm_time = toc - tic
    print(f"Computation time for direct method: {algorithm_time:.5f} s")
    return residuum_norm


# Benchmark algorithm for checking dependence time vs size
def direct_benchmark(N_values, a1, a2, a3):
    whole_time = []
    for N in N_values:
        A, b = sets_of_equations(N, a1, a2, a3)
        L = np.identity(N)
        U = np.zeros((N, N))

        tic = time.time()
        for i in range(N):
            for j in range(i, N):
                U[i, j] = A[i, j] - sum(L[i, k] * U[k, j] for k in range(i))
            for j in range(i + 1, N):
                L[j, i] = (A[j, i] - sum(L[j, k] * U[k, i] for k in range(i))) / U[i, i]

        y = np.linalg.solve(L, b)
        x = np.linalg.solve(U, y)
        residuum_norm = np.linalg.norm(A @ x - b)
        toc = time.time()
        whole_time.append(toc - tic)
    return whole_time




