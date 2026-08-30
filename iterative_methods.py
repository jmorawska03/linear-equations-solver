import numpy as np
import time
from equations import sets_of_equations

# Algorithms are implemented from laboratory instructions nr 3
def jacobi_method(N, a1, a2, a3):
    A, b = sets_of_equations(N, a1, a2, a3)
    x = np.ones((N, 1))
    L = np.tril(A, -1)
    U = np.triu(A, 1)
    D = np.diag(np.diag(A))
    M = -np.linalg.solve(D, (L + U))
    w = np.linalg.solve(D, b)
    iteration_norm = np.linalg.norm(A @ x - b)
    residuum_norm = [iteration_norm]
    iteration_count = 0

    tic = time.time()
    while iteration_norm > 10**-9:
        x = M @ x + w
        iteration_norm = np.linalg.norm(A @ x - b)
        iteration_count += 1
        residuum_norm.append(iteration_norm)
    toc = time.time()
    algorithm_time = toc - tic
    print(f"Number of iterations for Jacobi method: {iteration_count}")
    print(f"Computation time for Jacobi method: {algorithm_time:.5f} s")
    print(f"Residuum norm for Jacobi method: {residuum_norm[-1]} \n")
    return residuum_norm, iteration_count


def gauss_seidel_method(N, a1, a2, a3):
    A, b = sets_of_equations(N, a1, a2, a3)
    x = np.ones((N, 1))
    L = np.tril(A, -1)
    U = np.triu(A, 1)
    D = np.diag(np.diag(A))
    T = D + L
    w = np.linalg.solve(T, b)
    iteration_norm = np.linalg.norm(A @ x - b)
    residuum_norm = [iteration_norm]
    iteration_count = 0

    tic = time.time()
    while iteration_norm > 10**-9:
        x = np.linalg.solve(-T, U @ x) + w
        iteration_norm = np.linalg.norm(A @ x - b)
        iteration_count += 1
        residuum_norm.append(iteration_norm)
    toc = time.time()
    algorithm_time = toc - tic
    print(f"Number of iterations for Gauss-Seidel method: {iteration_count}")
    print(f"Computation time for Gauss-Seidel method: {algorithm_time:.5f} s")
    print(f"Residuum norm for Gauss-Seidel method: {residuum_norm[-1]} \n")
    return residuum_norm, iteration_count

# Benchmark algorithms for checking dependence time vs size
def jacobi_benchmark(N_values, a1, a2, a3):
    whole_time = []

    for N in N_values:
        A, b = sets_of_equations(N, a1, a2, a3)
        x = np.ones((N, 1))
        L = np.tril(A, -1)
        U = np.triu(A, 1)
        D = np.diag(np.diag(A))
        M = -np.linalg.solve(D, (L + U))
        w = np.linalg.solve(D, b)
        iteration_norm = np.linalg.norm(A @ x - b)
        tic = time.time()

        while iteration_norm > 10**-9:
            x = M @ x + w
            iteration_norm = np.linalg.norm(A @ x - b)
        toc = time.time()
        whole_time.append(toc - tic)
    return whole_time


def gauss_seidel_benchmark(N_values, a1, a2, a3):
    whole_time = []

    for N in N_values:
        A, b = sets_of_equations(N, a1, a2, a3)
        x = np.ones((N, 1))
        L = np.tril(A, -1)
        U = np.triu(A, 1)
        D = np.diag(np.diag(A))
        T = D + L
        w = np.linalg.solve(T, b)
        iteration_norm = np.linalg.norm(A @ x - b)
        tic = time.time()

        while iteration_norm > 10**-9:
            x = np.linalg.solve(-T, U @ x) + w
            iteration_norm = np.linalg.norm(A @ x - b)
        toc = time.time()
        whole_time.append(toc - tic)
    return whole_time

