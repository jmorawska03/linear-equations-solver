# Linear Equation Systems Solver
A Python-based project developed for the **Numerical Methods** course, focused on solving and analyzing a system of linear equations using **iterative** and **direct** numerical methods. It compares their convergence, residual norms and computational efficiency.


## Project Overview
The project solves a system of linear equations in the form `Ax = b`, where `A` is a five-diagonal band matrix of size `N × N`, `x` is the solution vector, and `b` is the excitation. The system size is `N = 1209`, with matrix coefficients `a1 = 7` and `a2 = a3 = -1`. The elements of the right-hand side are defined as `b_n = sin(n · 8)`, where `n` denotes the index and ranges from `1` to `N`.

The project implements three numerical methods:
* **Jacobi method** (iterative)
* **Gauss-Seidel method** (iterative)
* **LU factorization** (direct)


## Technologies
* **Language:** Python 3
* **Libraries:** `numpy` for numerical computations, `matplotlib.pyplot` for result visualization and `timeit` for measuring execution time.


## Key Features
* **Iterative Methods:** Implements the Jacobi and Gauss-Seidel methods, progressively improving the solution until the required accuracy is reached.
* **LU Factorization:** Implements a direct solution method based on the Doolittle algorithm. The matrix is decomposed into a lower triangular matrix `L` and an upper triangular matrix `U`, allowing the system to be solved in a finite number of steps.
* **Residual Analysis:** Computes the residual vector `r(k) = Ax(k) - b` and its norm to assess the accuracy of the obtained solution. For iterative methods, it is also used to monitor convergence and determine when the specified tolerance has been met.
* **Performance Analysis:** Measures the execution time, number of iterations, and residual norm for different matrix sizes (`N = 100, 500, 1000, 2000, 3000`), allowing the computational efficiency and convergence of the methods to be compared.
* **Data Visualization:** Generates charts presenting the computational time of the implemented methods using both linear and logarithmic scales.


## Report
The detailed description of the algorithms, results and diagrams are presented in the project report.
**[View the full report sprawozdanie.pdf)](Sprawozdanie.pdf)**


## Setup and Execution
1. Install required libraries:
```bash
pip install numpy matplotlib timeit
```
2. Run the script:
```bash
python main.py
```
The generated plots will appear in the `plots/` folder.


## Project Conclusions
The analysis showed that the **Gauss-Seidel method converges in fewer iterations** but the Jacobi achieves significantly shorter execution times. Both iterative techniques provide sufficient accuracy when the convergence conditions are satisfied.
The **LU factorization** provides the highest precision, but its computational time increases rapidly with the size of the matrix. For `N = 3000`, it required **2700.924 s**, compared with **0.104 s** for the Jacobi approach and **5.895 s** for the Gauss-Seidel.
The experiments confirmed that iterative algorithms are more suitable for large systems due to their approximately **O(n²)** complexity, while the direct one has **O(n³)**. However, the choice of method should depend on the required accuracy, matrix size and convergence conditions.
