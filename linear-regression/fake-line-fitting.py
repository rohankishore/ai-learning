"""
Goal: generate `y = 3x + 2 + noise`, learn `w` and `b` with gradient descent, plot the fitted line
"""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng() #initialize the random num generator

x = rng.integers(low=1, high=100, endpoint=True)  # random vals required for x
noise = np.random.randn(100) #random vals for noise

"""
Notes for myself here. low is inclusive while high isnt. So adding endpoint=True makes the high inclusive too. 
Or you can just make high += 1 , but that didnt amaze me much :)
"""

y = 3*x + 2 + noise #no need of loop. this is called vectorization or broadcasting.

lr = 1 # learning rate

w,b = 0.0 ,0.0 #initial w and b
epochs = 2000 # max epoch count

for epoch in range(epochs):
    y_pred = w*x + b #predicted y value
    error = y_pred - y
    loss = np.mean((error**2))

    dw = 2 * np.mean(error * x) 
    db = 2 * np.mean(error)

    w = w - lr * dw
    b = b - lr * db

    """
    the math for this is in README.
    """

    if epoch % 200 == 0: #increase to 500 for fewer updates, or to 50 for much more. this is done to not flood the terminal.
        print(epoch, loss, w, b)

print(f"Final: {w}, {b}") #should be roughly 3 or 2


# now to the plotting part
plt.scatter(x,y)
xs = np.linspace(0,10,100)

"""
A straight line is completely defined by two points, or by evaluating it across a grid of x -values. 
np.linspace(0, 10, 100) creates 100 evenly spaced points from 0 to 100
"""

plt.plot(xs, (w*xs + b), color="red")