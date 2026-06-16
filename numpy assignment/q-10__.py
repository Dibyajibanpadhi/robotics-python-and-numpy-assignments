import numpy as np

a = np.array([
    [1,2,3],
    [4,5,6]
])

print("Shape:", a.shape)
print("Size:", a.size)
print("Dimensions:", a.ndim)
print("Datatype:", a.dtype)

new_array = a.astype(float)

print("\nChanged Datatype:")
print(new_array)