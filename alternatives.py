"""Alternative implementations for comparing complexity with synced submissions."""


def two_sum(nums, target):
    """Remember earlier indices so each lookup takes constant time on average."""
    seen = {}
    for index, value in enumerate(nums):
        other = target - value
        if other in seen:
            return [seen[other], index]
        seen[value] = index
    raise ValueError("No pair adds up to the target")


def count_odds(low, high):
    """Subtract the number of odd integers below low from the count through high."""
    return (high + 1) // 2 - low // 2


def integer_sqrt(x):
    """Keep low feasible and high infeasible for a nonnegative integer x."""
    low, high = 0, x + 1
    while high - low > 1:
        mid = (low + high) // 2
        if mid * mid <= x:
            low = mid
        else:
            high = mid
    return low


def median_sorted(a, b):
    """Partition the shorter array so the left half contains the extra item."""
    if len(a) > len(b):
        return median_sorted(b, a)
    if not b:
        raise ValueError("At least one input must be nonempty")
    n = len(a) + len(b)
    low, high = 0, len(a)
    while low <= high:
        i = (low + high) // 2
        j = (n + 1) // 2 - i
        if i and j < len(b) and a[i - 1] > b[j]:
            high = i - 1
        elif j and i < len(a) and b[j - 1] > a[i]:
            low = i + 1
        else:
            left = max(a[i - 1] if i else -float("inf"), b[j - 1] if j else -float("inf"))
            if n % 2:
                return left
            right = min(a[i] if i < len(a) else float("inf"), b[j] if j < len(b) else float("inf"))
            return (left + right) / 2
