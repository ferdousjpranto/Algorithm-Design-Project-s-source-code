def efcz(arr, n, e):
    start = 0
    end = n - 1
    while start <= end:
        mid = start + (end - start) // 2
        if arr[mid] == e:
            return mid
        elif arr[mid] < e:
            start = mid + 1
        else:
            end = mid - 1
    return 0

arr = [1, 2, 4, 7, 19, 35, 69, 74, 110]
target = 4

result = efcz(arr, len(arr), target)

if result == 0 and arr[0] != target:
    print("Element not found")
else:
    print(f"Element found at index: {result}")
