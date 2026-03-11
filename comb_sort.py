#!/usr/bin/env python3
"""Comb sort — improved bubble sort with shrinking gap."""
import sys, random
def comb_sort(arr):
    n = len(arr); gap = n; shrink = 1.3; swaps = 0; sorted_ = False
    while not sorted_:
        gap = max(1, int(gap / shrink))
        sorted_ = gap == 1
        for i in range(n - gap):
            if arr[i] > arr[i+gap]:
                arr[i], arr[i+gap] = arr[i+gap], arr[i]; sorted_ = False; swaps += 1
    return swaps
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    arr = random.sample(range(n*5), n)
    print(f"Input:  {arr[:15]}")
    s = comb_sort(arr)
    print(f"Sorted: {arr[:15]}")
    print(f"N={n}, swaps={s}")
