def quicksort(arr):


    def partition(a, low, high):
        pivot = a[high]  # last element as pivot
        i = low - 1

        for j in range(low, high):
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]

        a[i + 1], a[high] = a[high], a[i + 1]
        return i + 1

    def sort(a, low, high):
        if low < high:
            pivot_index = partition(a, low, high)
            sort(a, low, pivot_index - 1)
            sort(a, pivot_index + 1, high)

    sort(arr, 0, len(arr) - 1)

if __name__ == "__main__":
    arr = [10, 7, 8, 9, 1, 5]
    print("Original Array:", arr)

    quicksort(arr)

    print("Sorted Array:", arr)