import numpy as np
import math

A = np.array([[1,2],  # our base matrix A
             [4,3]])

A_t = np.matrix.transpose(A) # finding the transpose of A

B = A_t * A # multiplying A transpose by A

lamda, eigvects = np.linalg.eigh(B) #find eigenvalues and eigenvectors

"""
the variable is named lamda instead of lambda to avoid contradicting with the python builtin lambda.

lamda is going to be a numpy ndarray.
"""

singular_vals = np.sqrt(lamda) #find singular values

S = np.diag(singular_vals) #singular diagonal matrix
