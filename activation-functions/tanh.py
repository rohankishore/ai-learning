#tanh activation function
#formula method

import numpy as np

"""
Formula:

tanh = (np.exp(z) - np.exp(-z)) / (np.exp(z) + np.exp(-z))
"""

z = np.arr([-3, -2.5, -1, 0, 1, 2.5, 3])

numerator = np.exp(z) - np.exp(-z)
denominator = np.exp(z) + np.exp(-z)

tanh = numerator/denominator