def px4(arr, n):

    def partition(low, high):
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]

        return i + 1

    def quick_sort(low, high):
        if low < high:
            pivot_index = partition(low, high)

            quick_sort(low, pivot_index - 1)
            quick_sort(pivot_index + 1, high)

    quick_sort(0, n - 1)


arr = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

px4(arr, len(arr))

print("Sorted array:", arr)
