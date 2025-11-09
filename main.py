import numpy as np


def main():
    # Basic operations
    arr = np.array([1, 2, 3, 4, 5])
    print(f"Array: {arr}")
    print(f"Sum: {np.sum(arr)}")
    print(f"Mean: {np.mean(arr)}")
    print(f"Max: {np.max(arr)}")

    # 2D array (matrix)
    matrix = np.array([[1, 2, 3], [4, 5, 6]])
    print(f"\nMatrix:\n{matrix}")
    print(f"Shape: {matrix.shape}")


if __name__ == "__main__":
    main()
