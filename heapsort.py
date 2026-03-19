# heapsort.py
def max_heapify(arr, n, i):
    """Maintain max-heap property for subtree rooted at index i"""
    largest = i          # Initialize largest as root
    left = 2 * i + 1     # left child
    right = 2 * i + 2    # right child

    # Compare with left child
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Compare with right child
    if right < n and arr[right] > arr[largest]:
        largest = right

    # Change root if needed
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # swap
        max_heapify(arr, n, largest)  # heapify affected subtree


def build_max_heap(arr):
    """Build max-heap from unordered array"""
    n = len(arr)
    # Start from last non-leaf node and go up
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, n, i)


def heapsort(arr):
    """Sort array in ascending order using Heapsort"""
    n = len(arr)

    # Build max-heap
    build_max_heap(arr)

    # Extract elements from heap one by one
    for i in range(n - 1, 0, -1):
        # Move current root (max) to end
        arr[0], arr[i] = arr[i], arr[0]
        # Call max_heapify on reduced heap
        max_heapify(arr, i, 0)

    return arr  # for convenience — sorts in place


# For standalone testing
if __name__ == "__main__":
    import random
    test = [random.randint(1, 100) for _ in range(15)]
    print("Before:", test)
    heapsort(test)
    print("After: ", test)
