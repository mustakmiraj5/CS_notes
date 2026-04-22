arr = [64, 34, 25, 12, 22, 11, 90]

def bubble_sort(arr):
    global total_operations
    total_operations = 0
    n = len(arr)

    for i in range(n):
        for j in range(0, n-1):
            total_operations += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
bubble_sort(arr)
print(arr)
print("Total operations (basic):", total_operations)
# The steps of the bubble sort algorithm are as follows:
# 1. Start with the first element of the array and compare it with the next element.
# 2. If the first element is greater than the next element, swap them.
# 3. Move to the next element and repeat the process until the end of the array is reached. This completes one pass.
# 4. Repeat the process for the remaining unsorted  portion of the array until the entire array is sorted.
# The time complexity of bubble sort is O(n^2) in the worst and average cases, as it requires two nested loops to compare and swap elements. The best case time complexity is O(n) when the array is already sorted, as it only requires one pass to verify that the array is sorted. The space complexity is O(1) since it only uses a constant amount of additional space for temporary variables during swapping.

# Improved: optimized bubble sort — tracks if any swaps were made in a pass; if not, the array is already sorted, allowing for early termination.
def bubble_sort_optimized(arr):
    global total_operations_optimized
    total_operations_optimized = 0
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            total_operations_optimized += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
arr2 = [64, 34, 25, 12, 22, 11, 90]
bubble_sort_optimized(arr2)
print(arr2)
print("Total operations (optimized):", total_operations_optimized)
