# ===============================
# NumPy & Pandas Hands-on Practice
# Beginner Python + AI Learning
# ===============================

# ----- Import Libraries -----
import numpy as np
import pandas as pd

print("\n=== NumPy Basics ===")

# 1. Create Arrays
arr = np.array([1, 2, 3, 4, 5])
print("Array:", arr)

# 2. Array operations
print("Add 10:", arr + 10)
print("Multiply by 2:", arr * 2)
print("Square elements:", arr ** 2)

# 3. Create 2D Array (Matrix)
mat = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D Matrix:\n", mat)

# 4. Indexing
print("First element:", arr[0])
print("Element (Row 1, Col 2):", mat[0, 1])

# 5. Useful functions
print("Mean:", np.mean(arr))
print("Sum:", np.sum(arr))
print("Random numbers:", np.random.rand(3))


print("\n=== Pandas Basics ===")

# 1. Create a DataFrame (like Excel table)
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [24, 30, 22],
    "Score": [88, 92, 85]
}
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)

# 2. Access columns
print("\nNames:", df["Name"])

# 3. Summary statistics
print("\nStatistics:\n", df.describe())

# 4. Filtering data
print("\nStudents with score > 85:\n", df[df["Score"] > 85])

# 5. CSV Example (Optional: create a file first)
# df.to_csv("students.csv", index=False)
# df_read = pd.read_csv("students.csv")
# print("\nLoaded CSV:\n", df_read)
