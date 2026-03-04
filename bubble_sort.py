"""使用 Python 实现的冒泡排序程序。"""


def bubble_sort(nums: list[int]) -> list[int]:
    """返回升序排列后的新列表（不修改原列表）。"""
    arr = nums.copy()
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

    return arr


if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("原始数组:", data)
    print("排序结果:", bubble_sort(data))
