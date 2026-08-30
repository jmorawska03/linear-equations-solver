# Julia Morawska
# My index 198209
from iterative_methods import jacobi_method, gauss_seidel_method, jacobi_benchmark, gauss_seidel_benchmark
from direct_method import direct_method, direct_benchmark
from plots_for_project import  plot_iterative_methods, plot_time_for_size, plot_time_for_size_log

# Exercise A
c = 0
d = 9
e = 2
N = 1200 + 10 * c + d
a1 = 5 + e
a2 = a3 = -1

# Exercise B
print(f"Exercise: B")
jacobi_residuum_norm, jacobi_iteration_count = jacobi_method(N, a1, a2, a3)
gauss_seidel_residuum_norm, gauss_seidel_iteration_count = gauss_seidel_method(N, a1, a2, a3)
plot_iterative_methods(range(jacobi_iteration_count + 1), jacobi_residuum_norm, range(gauss_seidel_iteration_count + 1), gauss_seidel_residuum_norm, "Convergence of iterative methods B")

# Exercise C
a1 = 3
print(f"Exercise: C")
jacobi_residuum_norm, jacobi_iteration_count = jacobi_method(N, a1, a2, a3)
gauss_seidel_residuum_norm, gauss_seidel_iteration_count = gauss_seidel_method(N, a1, a2, a3)
plot_iterative_methods(range(jacobi_iteration_count + 1), jacobi_residuum_norm, range(gauss_seidel_iteration_count + 1), gauss_seidel_residuum_norm, "Convergence of iterative methods C")

# Exercise D
print(f"Exercise: D")
direct_residuum_norm = direct_method(N, a1, a2, a3)
print(f"Residuum norm for direct method: {direct_residuum_norm}")

# Exercise E
a1 = 5 + e
N = [100, 500, 1000, 2000, 3000]
jacobi_time = jacobi_benchmark(N, a1, a2, a3)
gauss_seidel_time = gauss_seidel_benchmark(N, a1, a2, a3)
direct_time = direct_benchmark(N, a1, a2, a3)
plot_time_for_size(N, jacobi_time, gauss_seidel_time, direct_time)
plot_time_for_size_log(N, jacobi_time, gauss_seidel_time, direct_time)



