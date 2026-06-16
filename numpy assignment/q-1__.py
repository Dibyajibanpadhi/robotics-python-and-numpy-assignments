import numpy as np

a = np.array([
    [11,22,33],
    [44,55,66],
    [77,88,99]
])

print("First Column:")
print(a[:,0])

print("\nLast Row:")
print(a[-1])

print("\nRequired Slice:")
print(a[0:2,1:3])