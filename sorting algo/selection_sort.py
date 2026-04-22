arr = [64, 34, 25, 12, 22, 11, 90]

def selection_sort(arr):
    global total_operations_1
    total_operations_1 = 0
    n = len(arr)

    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            total_operations_1 += 1
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

selection_sort(arr)
print(arr)
print("Total operations (basic):", total_operations_1)
# The steps of the selection sort algorithm are as follows:
# 1. Start with the first element of the array and assume it is the minimum.
# 2. Compare the minimum element with the rest of the elements in the array to find the actual minimum element.
# 3. If a smaller element is found, update the minimum index.
# 4. After the inner loop, swap the minimum element with the first element of the unsorted portion of the array.
# 5. Repeat the process for the next element until the entire array is sorted.
# The time complexity of selection sort is O(n^2) in all cases, as it requires two nested loops to compare and swap elements. The space complexity is O(1) since it only uses a constant amount of additional space for the minimum index and temporary variable during swapping.

# Improved: bidirectional selection sort — finds min and max in each pass,
# placing them at both ends simultaneously, halving the number of passes.
# The improved version uses bidirectional selection sort — it finds both the minimum and maximum in each pass, placing them at opposite ends simultaneously. This halves the number of passes (O(n/2) passes vs O(n)), though the time complexity remains O(n²).

# Key change: the if max_idx == left check handles the edge case where the max element was at the left position and just got swapped away.
def selection_sort_improved(arr):
    global total_operations_2
    total_operations_2 = 0

    left, right = 0, len(arr) - 1

    while left < right:
        min_idx, max_idx = left, left

        for j in range(left, right + 1):
            total_operations_2 += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
            if arr[j] > arr[max_idx]:
                max_idx = j

        arr[left], arr[min_idx] = arr[min_idx], arr[left]

        if max_idx == left:
            max_idx = min_idx

        arr[right], arr[max_idx] = arr[max_idx], arr[right]

        left += 1
        right -= 1

arr2 = [64, 34, 25, 12, 22, 11, 90]
selection_sort_improved(arr2)
print(arr2)
print("Total operations (improved):", total_operations_2)
