import numpy as np                       # bring in the NumPy toolbox

cost  = np.array([120.0, 45.0, 300.0, 80.0])
price = np.array([150.0, 60.0, 340.0, 85.0])

profit     = price - cost                # subtract every pair at once
disc_price = price * 0.95                # 5% off every price at once
margin_pct = profit / price * 100        # margin for every product

print("Profit per item:", profit)
print("Average margin %:", round(margin_pct.mean(), 2))
print("Items under 10% margin:", np.sum(margin_pct < 10))   # counts True values


names = np.array(["Rice", "Oil", "Dal", "Sugar", "Tea", "Salt", "Atta", "Biscuits", "Soap", "Ghee"])
cost  = np.array([360, 150, 120, 42, 95, 18, 380, 25, 32, 520])
price = np.array([420, 165, 150, 46, 130, 20, 410, 30, 40, 560])
discounted = price * 0.95
print("After 5% discount:", discounted)
margin = (price - cost) / price * 100
print("Margin %:", margin.round(1))
print(f"Average margin: {margin.mean():.1f}%")
print("Below 10%:", names[margin < 10])