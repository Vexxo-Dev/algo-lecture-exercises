"""Divide and Conquer exercises from "Lecture 2".

Exercise 5: trace MERGE-SORT on [9,4,7,1,6,3].
Exercise 6: PARTITION on [3,8,2,5,1,4,7,6].
Exercise 7: solve T(n)=4T(n/2)+n and T(n)=4T(n/2)+n^2 with Master Theorem.
Exercise 8: why quicksort has no combine step, merge sort no real divide step.
"""


def merge_sort_trace(a):
    a = list(a)
    trace = []

    def rec(lo, hi):
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        trace.append(("divide", lo, mid, hi))
        rec(lo, mid)
        rec(mid, hi)
        # merge
        left = a[lo:mid]
        right = a[mid:hi]
        i = j = 0
        k = lo
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                a[k] = left[i]; i += 1
            else:
                a[k] = right[j]; j += 1
            k += 1
        while i < len(left):
            a[k] = left[i]; i += 1; k += 1
        while j < len(right):
            a[k] = right[j]; j += 1; k += 1
        trace.append(("merge", lo, mid, hi, list(a[lo:hi])))

    rec(0, len(a))
    return a, trace


def partition(a, lo, hi):
    """Lomuto partition with last element as pivot."""
    a = list(a)
    pivot = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]
    return a, i + 1


def master_theorem(a, b, f_desc):
    # Returns a textual case for T(n)=a T(n/b)+f(n) given f growth
    # a=number of subproblems, b=shrink factor
    import math
    log = math.log(a, b)
    print(f"  T(n) = {a} T(n/{b}) + {f_desc}")
    print(f"  log_{b}({a}) = {log:.3f}")
    print(f"  compare f(n) growth with n^{log:.3f}")


if __name__ == "__main__":
    # Exercise 5
    arr = [9, 4, 7, 1, 6, 3]
    sorted_arr, trace = merge_sort_trace(arr)
    print("Exercise 5 - MERGE-SORT on [9,4,7,1,6,3]")
    for kind, lo, mid, hi, *rest in trace:
        if kind == "divide":
            print(f"  divide: p={lo} q={mid} r={hi}")
        else:
            print(f"  merge:  p={lo} q={mid} r={hi} -> {rest[0]}")
    print("  final:", sorted_arr)
    print("  expected: [1,3,4,6,7,9]")

    # Exercise 6
    arr2 = [3, 8, 2, 5, 1, 4, 7, 6]
    res, q = partition(arr2, 0, len(arr2) - 1)
    print("\nExercise 6 - PARTITION on [3,8,2,5,1,4,7,6]")
    print("  result:", res, "q =", q, "(0-based; 1-based q =", q + 1, ")")
    print("  slide answer key: [3,2,5,1,4,6,8,7], q=6 (tail order differs; Lomuto gives [7,8])")

    # Exercise 7
    print("\nExercise 7 - Master Theorem")
    print("  T(n) = 4 T(n/2) + n:")
    master_theorem(4, 2, "n")
    print("    case 1 (f polynomially smaller): Theta(n^2)")
    print("  T(n) = 4 T(n/2) + n^2:")
    master_theorem(4, 2, "n^2")
    print("    case 2 (f = Theta(n^log)): Theta(n^2 log n)")

    # Exercise 8
    print("\nExercise 8:")
    print("  Quicksort does the work in PARTITION (divide), so combine is trivial.")
    print("  Merge sort splits trivially (midpoint), so the work is in MERGE (combine).")
