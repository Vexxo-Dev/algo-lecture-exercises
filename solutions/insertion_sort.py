"""Insertion sort exercise from "Lecture 1".

Exercise: trace insertion sort on [6, 5, 3, 1, 8, 7, 2, 4].
Show the array after each iteration (each j).
"""


def insertion_sort_trace(a):
    a = list(a)
    n = len(a)
    steps = []
    for j in range(1, n):
        key = a[j]
        i = j - 1
        while i >= 0 and a[i] > key:
            a[i + 1] = a[i]
            i -= 1
        a[i + 1] = key
        steps.append((j, key, list(a)))
    return a, steps


if __name__ == "__main__":
    arr = [6, 5, 3, 1, 8, 7, 2, 4]
    sorted_arr, steps = insertion_sort_trace(arr)
    print("Insertion sort trace on", arr)
    for j, key, state in steps:
        print(f"  j={j} key={key}: {state}")
    print("  sorted:", sorted_arr)
    print("  expected sorted: [1, 2, 3, 4, 5, 6, 7, 8]")
