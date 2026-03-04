def quick_sort_in_place(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        p = partition(arr, low, high)
        quick_sort_in_place(arr, low, p - 1)
        quick_sort_in_place(arr, p + 1, high)


def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


if __name__ == "__main__":
    nums = [10, 7, 8, 9, 1, 5, 3, 3]
    print("Original:", nums)
    quick_sort_in_place(nums)
    print("Sorted:", nums)
