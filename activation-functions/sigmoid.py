#sigmoid function
# this file covers the raw formula method.
import numpy as np

# test array
z = np.array([-4.0, -1.5, 0.0, 1.5, 4.0])

"""
The formula for sigmoid is:

sigma = 1 / (1 + np.exp(-z))

we'll be finding the denominator seperately now
"""

denominator = 1 + np.exp(-z) #numpy's exp function



