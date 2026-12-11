"""
Goal: generate `y = 3x + 2 + noise`, learn `w` and `b` with gradient descent, plot the fitted line
"""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng() #initialize the random num generator



np.random.seed(0)

# data: generated once, before the loop
x = rng.random(100) * 10             # 100 values between 0 and 10

# can also just use [ x = np.random.rand(100) * 10 ] and it'll work fine. 

noise = np.random.randn(100) * 0.5
y = 3 * x + 2 + noise


lr = 0.01 # learning rate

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
plt.show()