import numpy as np
import time

print("===== NumPy Data Explorer =====\n")

# 1. ARRAY CREATION
print("1. Creating arrays\n")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.arange(1, 11)
arr3 = np.random.randint(10, 100, (3, 3))

print("Array 1:", arr1)
print("\nArray 2:", arr2)
print("\nRandom 3x3 Array:\n", arr3)

print("\n\n2. Indexing and slicing\n")
print("arr2[2] =", arr2[2])
print("arr2[2:7] =", arr2[2:7])
print("arr3 first row:", arr3[0])
print("arr3 first column:", arr3[:, 0])

print("\n\n3. Axis-wise mathematical operations\n")
print("Row-wise sum:", np.sum(arr3, axis=1))
print("Column-wise sum:", np.sum(arr3, axis=0))

print("\n\n4. Statistical operations\n")
print("Mean:", np.mean(arr3))
print("Median:", np.median(arr3))
print("Standard Deviation:", np.std(arr3))
print("Min:", np.min(arr3))
print("Max:", np.max(arr3))

print("\n\n5. Reshaping and broadcasting\n")
reshaped = arr2.reshape(2, 5)
print("Reshaped arr2 (2x5):\n", reshaped)

broadcast_add = reshaped + np.array([1, 2, 3, 4, 5])
print("\nBroadcast result:\n", broadcast_add)

print("\n\n6. Saving & loading array\n")
np.save("sample_data.npy", arr3)
loaded = np.load("sample_data.npy")
print("Loaded array:\n", loaded)

print("\n\n7. Performance comparison\n")

size = 1_000_000
np_arr = np.arange(size)
py_list = list(range(size))

start = time.time()
np_arr2 = np_arr * 2
numpy_time = time.time() - start

start = time.time()
py_list2 = [x * 2 for x in py_list]
python_time = time.time() - start

print(f"NumPy time: {numpy_time:.5f} sec")
print(f"Python list time: {python_time:.5f} sec")

print("\nNumPy is faster by:", round(python_time / numpy_time, 2), "times!")
print("\n===== END OF PROJECT =====")
