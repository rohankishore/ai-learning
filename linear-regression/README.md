# #1 Linear Regression

The linear regression model aims to find the optimal values for w and b that minimize the difference between the predicted values and the actual observations. The weight (w) governs the influence of the input variable, determining the slope of the fitted line, while the bias (b) allows for an adjustment of the line’s position on the y-axis. The interplay of these components forms the basis for constructing an effective linear regression model that accurately captures the underlying relationships within the data.

Practising few projects on linear regression to get a grasp on the topic. Here's a small checklist for myself:

- [✅] **1. Fake line fitting**: generate `y = 3x + 2 + noise`, learn `w` and `b` with gradient descent, plot the fitted line
- [✅] **2. MSE and RMSE**: PRactice MSE and RMSE
- [✅] **3. Study hours vs marks**: make your own small dataset and predict marks for a new input
- [ ] **4. Normal equation version**: solve with `w = (XᵀX)⁻¹Xᵀy` in NumPy and compare with your gradient descent result
- [ ] **5. Learning rate experiment**: try several learning rates, plot the loss curves, find when it diverges
- [ ] **6. Multi-feature house prices**: area, bedrooms, age; normalize features and compare training speed with and without it
- [ ] **7. Polynomial regression**: add `x²`, `x³` features, fit curves, and watch overfitting happen at high degrees
- [ ] **8. Train/test split and metrics**: implement MSE and R² yourself, evaluate on held-out data
- [ ] **9. Regularization (Ridge/Lasso)**: add an L2 or L1 penalty and see how it tames overfitting from project 7
- [ ] **10. Compare with scikit-learn**: check your weights, MSE, and R² match `LinearRegression` and `Ridge`

⭐⭐ MIGHT ALSO INCLUDE OTHER PROJECTS / COURSEWORKS WHICH COINCIDES WITH THIS TOPIC. 


# Materials

Few materials that i found. Will keep updating here.

1. https://medium.com/@pritioli/implementing-linear-regression-from-scratch-747343634494