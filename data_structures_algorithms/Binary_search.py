
#Binary search
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= len(arr):
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

print(binary_search([1, 2, 3, 5, 7], 8))
