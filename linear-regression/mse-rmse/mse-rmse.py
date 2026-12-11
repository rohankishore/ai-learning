"""
Goal: create functions to calc mse and rmse
"""

import numpy as np
from math import sqrt

# test arrays
actual = np.array([10.0, 20.0, 30.0])
predicted = np.array([12.0, 18.0, 33.0])

def mse_rmse(actual, predicted):
    err_sum = 0 #init sum of errors as zero

    for y, y_hat in zip(actual, predicted):
        err_sum = err_sum + ((y-y_hat)**2) #sum of errors. y-y_hat is the prediction error

    mean_error_sum = err_sum / float(len(actual)) #convert to float to avoid TypeErrors
    rmse = sqrt(mean_error_sum)

    print("MSE: ", mean_error_sum)
    print("RMSE: ", rmse)

mse_rmse(actual, predicted)