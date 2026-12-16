def px3(arr, n):
    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]


arr = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

px3(arr, len(arr))

print("Sorted array:", arr)
