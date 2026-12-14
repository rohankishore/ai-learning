import numpy as np
import math

A = np.array([[1,2],  # our base matrix A
             [4,3]])

A_t = np.matrix.transpose(A) # finding the transpose of A

B = A_t @ A # multiplying A transpose by A

lamda, eigvects = np.linalg.eigh(B) #find eigenvalues and eigenvectors

"""
the variable is named lamda instead of lambda to avoid contradicting with the python builtin lambda.

lamda is going to be a numpy ndarray.
"""

idx = np.argsort(lamda)[::-1]
lamda = np.clip(lamda[idx], 0, None)  # guard against tiny negative floating-point noise
V = eigvects[:, idx]  # right singular vectors as columns, aligned with lamda
Vt = V.T  # V^T for A = U @ S @ Vt

singular_vals = np.sqrt(lamda)  # singular values in descending order
S = np.diag(singular_vals)  # singular diagonal matrix

U = (A @ V) / singular_vals  # divide each column j of (A @ V) by singular_vals[j]

# Quick sanity check
reconstructed = U @ S @ Vt
print("U:\n", U)
print("S:\n", S)
print("Vt:\n", Vt)
print("Matches A?", np.allclose(A, reconstructed))