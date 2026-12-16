def px1(arr, n):
    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


arr = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

px1(arr, len(arr))

print("Sorted array:", arr)
