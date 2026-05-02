import math

def ternary_search(arr, key, low, high):
    comparisons = [0]
    
    def _search(arr, key, low, high):
        if high < low:
            return -1
        
        mid1 = low + (high - low) // 3
        mid2 = high - (high - low) // 3
        
        comparisons[0] += 1
        if arr[mid1] == key:
            return mid1
        
        comparisons[0] += 1
        if arr[mid2] == key:
            return mid2
        
        comparisons[0] += 1
        if key < arr[mid1]:
            return _search(arr, key, low, mid1 - 1)
        elif key > arr[mid2]:
            return _search(arr, key, mid2 + 1, high)
        else:
            return _search(arr, key, mid1 + 1, mid2 - 1)
    
    result = _search(arr, key, low, high)
    return result, comparisons[0]

# Test cases
arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 30, 32, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80]
n = len(arr)

print("=" * 60)
print("       TERNARY SEARCH ALGORITHM - OUTPUT")
print("=" * 60)
print(f"\nArray: {arr}")
print(f"Array size (n): {n}")
print()

test_keys = [1, 35, 80, 25, 100]
print(f"{'Key':<10} {'Index':<10} {'Comparisons':<15} {'Found?':<10}")
print("-" * 45)
for key in test_keys:
    idx, comps = ternary_search(arr, key, 0, n-1)
    found = "YES" if idx != -1 else "NO"
    print(f"{key:<10} {idx if idx != -1 else 'N/A':<10} {comps:<15} {found:<10}")

print()
print("=" * 60)
print("  RECURRENCE RELATION ANALYSIS")
print("=" * 60)
print()
print("Recurrence: T(n) = T(n/3) + 2  [worst case: 2 comparisons per step]")
print()
print("Solving for n = 3^k:")
print()
print(f"{'k':<6} {'n=3^k':<10} {'T(n) theoretical':<20} {'log3(n)':<15}")
print("-" * 51)
for k in range(1, 8):
    n_val = 3**k
    t_n = 2*k  # T(n) = 2*log3(n)
    log3n = math.log(n_val, 3)
    print(f"{k:<6} {n_val:<10} {t_n:<20} {log3n:<15.1f}")

print()
print("=" * 60)
print("  COMPARISON: TERNARY vs BINARY SEARCH")
print("=" * 60)
print()
print(f"{'n':<10} {'Binary O(log2 n)':<25} {'Ternary O(log3 n)':<25}")
print("-" * 60)
for n_val in [10, 100, 1000, 10000, 100000]:
    binary = round(math.log2(n_val), 2)
    ternary = round(math.log(n_val, 3), 2)
    print(f"{n_val:<10} {binary:<25} {ternary:<25}")

print()
print("CONCLUSION:")
print("Binary Search: O(log2 n) comparisons")
print("Ternary Search: O(2*log3 n) = O(log n) comparisons")
print("Binary Search is MORE efficient despite Ternary dividing into 3 parts!")
print("Because Ternary makes 2 comparisons per step vs 1 for Binary.")
print("=" * 60)