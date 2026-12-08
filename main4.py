#health care analaysis
#columns:patient 1,patient 2 and patient 3
#row : three illustrative timing reading of heart rate
import numpy as np
heart_rate=np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90]
])


#average heart  rate of each patient
print(heart_rate.mean(axis = 0))


#readings above thresold 80
print(heart_rate>80)


