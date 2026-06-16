import numpy as np

a = np.arange(1,13)

print("3 x 4")
print(a.reshape(3,4))

print("\n2 x 6")
print(a.reshape(2,6))

print("\n2 x 3 x 2")
print(a.reshape(2,3,2))