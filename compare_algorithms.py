import random
import time
import sys
from merge_sort import merge_sort
from quick_sort import quick_sort

def generate_data(size, case):
    # Generates datasets: sorted, reverse, or random
    if case == "sorted":
        return list(range(size))
    elif case == "reverse":
        return list(range(size, 0, -1))
    elif case == "random":
        return [random.randint(0, size) for _ in range(size)]

def measure_time(func, data):
    # Measures execution time for given function and data
    start = time.perf_counter()
    func(data)
    end = time.perf_counter()
    return end - start

if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    sizes = [1000, 5000, 10000]
    cases = ["sorted", "reverse", "random"]
    for size in sizes:
        for case in cases:
            data = generate_data(size, case)
            t_merge = measure_time(merge_sort, data)
            t_quick = measure_time(quick_sort, data)
            print(f"Size: {size}, Case: {case}, MergeSort: {t_merge:.5f}s, QuickSort: {t_quick:.5f}s")
