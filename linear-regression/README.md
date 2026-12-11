# #1 Linear Regression

Practising few projects on linear regression to get a grasp on the topic. Here's a small checklist for myself:

- [✅] **1. Fake line fitting**: generate `y = 3x + 2 + noise`, learn `w` and `b` with gradient descent, plot the fitted line
- [ ] **2. Loss curve plot**: track MSE every epoch and plot it to confirm it goes down
- [ ] **3. Study hours vs marks**: make your own small dataset and predict marks for a new input
- [ ] **4. Normal equation version**: solve with `w = (XᵀX)⁻¹Xᵀy` in NumPy and compare with your gradient descent result
- [ ] **5. Learning rate experiment**: try several learning rates, plot the loss curves, find when it diverges
- [ ] **6. Multi-feature house prices**: area, bedrooms, age; normalize features and compare training speed with and without it
- [ ] **7. Polynomial regression**: add `x²`, `x³` features, fit curves, and watch overfitting happen at high degrees
- [ ] **8. Train/test split and metrics**: implement MSE and R² yourself, evaluate on held-out data
- [ ] **9. Regularization (Ridge/Lasso)**: add an L2 or L1 penalty and see how it tames overfitting from project 7
- [ ] **10. Compare with scikit-learn**: check your weights, MSE, and R² match `LinearRegression` and `Ridge`


## 1. Fake Line Fitting

### Output
![alt text](image.png)

```bash

0 380.8758389318926 2.298062886990208 0.34978053230568323
200 0.33072352132612404 3.1025935956608452 1.3681499704705558
400 0.26405382743810696 3.050695184630883 1.7159909693410615
600 0.2536080753591701 3.030152382276452 1.8536758955026604
800 0.25197144362844937 3.022020982486012 1.9081753333310965
1000 0.2517150175327729 3.018802353332541 1.9297476928218487
1200 0.2516748409057961 3.0175283323897073 1.9382866193234982
1400 0.2516685460653627 3.017024040256198 1.941666558631102
1600 0.2516675597950094 3.016824427716585 1.9430044305194347
1800 0.25166740526699216 3.01674541564536 1.9435339965934655
Final: 3.0167142356880348, 1.9437429753904205

```