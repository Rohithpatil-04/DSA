import numpy as np
consumption = np.array([
    [2.4,3.2,2.1,1.4],
    [2.5,5.6,3.5,2.8],
    [3.6,3.9,3.7,5.8]
])

#average consumption
print("average consumption :",np.mean(consumption))
print("consumption variation:",np.std(consumption))

print("peak consumption:",np.max(consumption))
print("peak hour:",np.argmax(consumption))