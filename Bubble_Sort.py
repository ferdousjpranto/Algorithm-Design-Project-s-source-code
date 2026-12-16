def px2(arr, n):
    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break


arr = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

px2(arr, len(arr))

print("Sorted array:", arr)
