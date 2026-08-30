import matplotlib.pyplot as plt

# Plot for comparing iterative methods
def plot_iterative_methods(jacobi_num_of_iterations, jacobi_residuum_norm, gauss_seidel_num_of_iterations, gauss_seidel_residuum_norm, title):
    plt.figure(figsize=(16, 8))
    plt.plot(jacobi_num_of_iterations, jacobi_residuum_norm, label="Jacobi method", color="blue")
    plt.plot(gauss_seidel_num_of_iterations, gauss_seidel_residuum_norm, label="Gauss-Seidel method", color="orange")
    plt.yscale("log")
    plt.title(title)
    plt.xlabel("Number of iterations")
    plt.ylabel("Residuum standard")
    plt.legend()
    plt.grid()
    #plt.savefig("plots/" + title + ".png")
    plt.show()

# Plots for comparing time vs matrix size for each method
def plot_time_for_size(N_values, jacobi_algorithm_time, gauss_seidel_algorithm_time, direct_algorithm_time):
    plt.figure(figsize=(16, 8))
    plt.plot(N_values, jacobi_algorithm_time, color='blue', label="Computing time for Jacobi method")
    plt.plot(N_values, gauss_seidel_algorithm_time, color='orange', label="Computing time for Gauss-Seidel method")
    plt.plot(N_values, direct_algorithm_time, color='green', label="Computing time for direct method")
    plt.title("Computing time for size of matrix")
    plt.xlabel("Size of matrix")
    plt.ylabel("Computing time (s)")
    plt.legend()
    plt.grid()
    #plt.savefig("plots/" + "Computing time for size of matrix.png")
    plt.show()

def plot_time_for_size_log(N_values, jacobi_algorithm_time, gauss_seidel_algorithm_time, direct_algorithm_time):
    plt.figure(figsize=(16, 8))
    plt.plot(N_values, jacobi_algorithm_time, color='blue', label="Computing time for Jacobi method")
    plt.plot(N_values, gauss_seidel_algorithm_time, color='orange', label="Computing time for Gauss-Seidel method")
    plt.plot(N_values, direct_algorithm_time, color='green', label="Computing time for direct method")
    plt.yscale("log")
    plt.title("Computing time for size of matrix (logarithmic)")
    plt.xlabel("Size of matrix")
    plt.ylabel("Computing time (s)")
    plt.legend()
    plt.grid()
    #plt.savefig("plots/" + "Computing time for size of matrix logarithmic.png")
    plt.show()

