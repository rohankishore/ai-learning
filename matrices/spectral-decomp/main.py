import numpy as np

# Symmetric matrix A (A == A.T)
A = np.array([[5.0, 2.0], [2.0, 2.0]])

# Spectral decomposition: real eigenvalues w, orthonormal eigenvectors Q
w, Q = np.linalg.eigh(A)

# 1. Reconstruct A = Q @ diag(w) @ Q.T
A_rec = (Q * w) @ Q.T
print("Eigenvalues:", w)
print("Eigenvectors (columns of Q):\n", Q)
print("Reconstruction error:", np.linalg.norm(A - A_rec))

# 2. Check A @ v_i == w_i * v_i for each column
for i in range(len(w)):
    v = Q[:, i]
    print(f"Mode {i} error ||A v - w v||:", np.linalg.norm(A @ v - w[i] * v))

# 3. Contrast with non-symmetric matrix using np.linalg.eig
B = np.array([[5.0, 6.0], [1.0, 2.0]])
w_b, V_b = np.linalg.eig(B)
print("\nNon-symmetric B eigenvalues:", w_b)
print("V_b.T @ V_b (not orthogonal):\n", np.round(V_b.T @ V_b, 4))