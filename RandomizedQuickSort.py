import random
import sys
import time

sys.setrecursionlimit(20000)


def randomized_quicksort(arr):

    def partition(a, low, high):
        # Choose random pivot
        pivot_index = random.randint(low, high)
        a[pivot_index], a[high] = a[high], a[pivot_index]

        pivot = a[high]
        i = low - 1

        for j in range(low, high):
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]

        a[i + 1], a[high] = a[high], a[i + 1]
        return i + 1

    def sort(a, low, high):
        # Tail recursion optimization (reduces recursion depth)
        while low < high:
            p = partition(a, low, high)

            # Recurse on smaller side first (important fix)
            if p - low < high - p:
                sort(a, low, p - 1)
                low = p + 1
            else:
                sort(a, p + 1, high)
                high = p - 1

    sort(arr, 0, len(arr) - 1)

if __name__ == "__main__":

    arr = list(range(10000))

    start = time.time()
    randomized_quicksort(arr)
    end = time.time()

    print("Sorted successfully.")
    print("Time taken:", end - start)