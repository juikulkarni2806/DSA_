#Sales Analysis
import numpy as np
#row=product
#column=sales
sales=np.array([
    [100,120,340,160,135],
    [141,152,153,163,110],
    [132,156,164,152,105]
])
print(sales)
products=np.array(
    ["Laptop","Mouse","Headphones","Mobile","Laptop Stand"]
)
#row wise=axis=1
#column wise=axis=0
total_sales=sales.sum(axis=0)
print(total_sales)
# Ave sales per day
daily_avg=sales.mean(axis=0)
print(daily_avg)

#Best Selling Product
print(products[np.argmax(total_sales)])