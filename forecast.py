import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Đọc dữ liệu từ Excel
df = pd.read_excel("coca_cola_financials.xlsx")

# Biến đầu vào
X = df[['Year']]

# Biến đầu ra
y_revenue = df['Revenue']
y_cost = df['Cost']

# Tạo mô hình
model_rev = LinearRegression()
model_cost = LinearRegression()

# Huấn luyện mô hình
model_rev.fit(X, y_revenue)
model_cost.fit(X, y_cost)

# Các năm cần dự báo
future_years = pd.DataFrame({
    'Year': [2026, 2027, 2028, 2029, 2030]
})

# Dự báo
forecast_revenue = model_rev.predict(future_years[['Year']])
forecast_cost = model_cost.predict(future_years[['Year']])

# Gán kết quả
future_years['Forecast Revenue'] = forecast_revenue
future_years['Forecast Cost'] = forecast_cost
future_years['Forecast Profit'] = (
    future_years['Forecast Revenue']
    - future_years['Forecast Cost']
)

# Làm tròn
future_years = future_years.round(2)

# In kết quả
print(future_years)

# Lưu ra Excel
future_years.to_excel("forecast_result.xlsx", index=False)

# Vẽ biểu đồ
plt.figure(figsize=(8, 5))
plt.plot(df['Year'], df['Revenue'], marker='o', label='Actual Revenue')
plt.plot(
    future_years['Year'],
    future_years['Forecast Revenue'],
    marker='o',
    linestyle='--',
    label='Forecast Revenue'
)
plt.xlabel('Year')
plt.ylabel('Revenue')
plt.title('Revenue Forecast')
plt.legend()
plt.grid(True)
plt.show()