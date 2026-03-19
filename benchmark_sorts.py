# benchmark_sorts.py
import time
import random
import copy
from heapsort import heapsort

# Reuse your randomized_quicksort from Assignment 3 (copy here or import)
def randomized_partition(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def randomized_quicksort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        pi = randomized_partition(arr, low, high)
        randomized_quicksort(arr, low, pi - 1)
        randomized_quicksort(arr, pi + 1, high)

def timed_sort(sort_func, arr, name=""):
    arr_copy = copy.deepcopy(arr)
    start = time.perf_counter()
    if name == "heapsort":
        sort_func(arr_copy)
    elif name == "quicksort":
        sort_func(arr_copy, 0, len(arr_copy)-1)
    else:  # sorted
        sorted(arr_copy)
    return time.perf_counter() - start

if __name__ == "__main__":
    sizes = [10_000, 50_000, 100_000]
    print("Sorting benchmark: Heapsort vs Randomized Quicksort vs Python sorted\n")

    for n in sizes:
        print(f"\nInput size: {n:,}")

        # Random data
        data = [random.randint(1, 1_000_000) for _ in range(n)]

        t_heap = timed_sort(heapsort, data, "heapsort")
        t_quick = timed_sort(randomized_quicksort, data, "quicksort")
        t_py = timed_sort(sorted, data, "sorted")

        print(f"  Random     → HeapSort: {t_heap:8.4f}s   Quick: {t_quick:8.4f}s   Python: {t_py:8.4f}s")

        # Nearly sorted (small perturbation)
        nearly = list(range(n))
        for _ in range(n // 50):
            i, j = random.randrange(n), random.randrange(n)
            nearly[i], nearly[j] = nearly[j], nearly[i]

        t_heap = timed_sort(heapsort, nearly, "heapsort")
        t_quick = timed_sort(randomized_quicksort, nearly, "quicksort")
        t_py = timed_sort(sorted, nearly, "sorted")

        print(f"  Nearly-sorted → HeapSort: {t_heap:8.4f}s   Quick: {t_quick:8.4f}s   Python: {t_py:8.4f}s")
