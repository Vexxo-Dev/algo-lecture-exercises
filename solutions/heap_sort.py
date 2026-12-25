"""Heap Sort exercises from "Heap Sort" lecture.

Exercise 5: BUILD-MAX-HEAP on A = [3, 9, 2, 1, 4, 5].
Exercise 6: HEAPSORT first and second iterations on [16,14,10,8,7,9,3,2,4,1].
Exercise 7: Insert 15 into max-heap [16,14,10,8,7,9,3].
Exercise 8: why BUILD-MAX-HEAP starts at floor(n/2) and goes down to 1.
"""


def max_heapify(a, i, size, compares=None):
    """Sink a[i] in a max-heap of given size. 0-based index."""
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i
        if left < size:
            if compares is not None:
                compares[0] += 1
            if a[left] > a[largest]:
                largest = left
        if right < size:
            if compares is not None:
                compares[0] += 1
            if a[right] > a[largest]:
                largest = right
        if largest == i:
            break
        a[i], a[largest] = a[largest], a[i]
        i = largest


def build_max_heap(a):
    a = list(a)
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(a, i, n)
    return a


def heap_sort(a):
    a = list(a)
    n = len(a)
    build_max_heap_inplace(a)
    size = n
    for _ in range(n - 1):
        a[0], a[size - 1] = a[size - 1], a[0]
        size -= 1
        max_heapify(a, 0, size)
    return a


def build_max_heap_inplace(a):
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(a, i, n)


def heap_insert(a, key):
    a = list(a)
    a.append(key)
    i = len(a) - 1
    while i > 0:
        parent = (i - 1) // 2
        if a[parent] < a[i]:
            a[parent], a[i] = a[i], a[parent]
            i = parent
        else:
            break
    return a


if __name__ == "__main__":
    # Exercise 5
    res5 = build_max_heap([3, 9, 2, 1, 4, 5])
    print("Exercise 5 - BUILD-MAX-HEAP([3,9,2,1,4,5]):", res5)
    print("  expected: [9, 4, 5, 1, 3, 2]")

    # Exercise 6
    a = [16, 14, 10, 8, 7, 9, 3, 2, 4, 1]
    n = len(a)
    size = n
    a[0], a[size - 1] = a[size - 1], a[0]
    size -= 1
    max_heapify(a, 0, size)
    print("\nExercise 6 - after iteration 1:", a, "heap size", size)
    print("  expected: [14, 8, 10, 4, 7, 9, 3, 2, 1, 16]")
    a[0], a[size - 1] = a[size - 1], a[0]
    size -= 1
    max_heapify(a, 0, size)
    print("Exercise 6 - after iteration 2:", a, "heap size", size)
    print("  expected: [10, 8, 9, 4, 7, 1, 3, 2, 14, 16]")

    # Exercise 7
    res7 = heap_insert([16, 14, 10, 8, 7, 9, 3], 15)
    print("\nExercise 7 - insert 15:", res7)
    print("  expected: [16, 15, 10, 14, 7, 9, 3, 8]")

    # Exercise 8: explanation
    print("\nExercise 8 - why start at floor(n/2) down to 1:")
    print("  MAX-HEAPIFY needs both subtrees to be heaps. Leaves (indices > n//2)")
    print("  are already heaps. Going bottom-up guarantees this at every step.")
