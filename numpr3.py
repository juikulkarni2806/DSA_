#Health Care Analysis
#columns:patient 1, patient 2, patient 3
#row:3 heart rate time
import numpy as np
heart_rate=np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90]
])
#average
print(heart_rate.mean(axis=0))
#highest
print(heart_rate.max(axis=0))
#above 80
print(heart_rate>80)