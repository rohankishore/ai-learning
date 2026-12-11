import numpy as np
import math

hours = np.array([1,2,3,4,5]) #x
marks = np.array([50,55,65,70,80]) #y

hrs_mean = np.mean(hours) #x_bar
marks_mean = np.mean(marks) #y-bar

mean_diff_hrs = (hours - hrs_mean) #x-x_bar
mean_diff_mrks = (marks - marks_mean) #y-y_bar

prod = mean_diff_mrks * mean_diff_hrs
prod_sigma = np.sum(prod) # sum of products of x-x_bar and y-y_bar

sq_mean_diff_sum = 0


slope = (prod_sigma / (np.sum(mean_diff_hrs**2))) #b1

intercept = marks_mean - (slope*hrs_mean) #b0

x = float(input("Enter hours studied: ")) #hours student studied

marks_pred = intercept + (slope * x) #where x is the hours the student studied

print(marks_pred)