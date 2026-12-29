class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # Only search the smaller array. The other cut is fixed by the left size.
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        left_size = (m + n + 1) // 2
        low, high = 0, m
        while low <= high:
            i = (low + high) // 2
            j = left_size - i
            a_left = nums1[i - 1] if i else float("-inf")
            a_right = nums1[i] if i < m else float("inf")
            b_left = nums2[j - 1] if j else float("-inf")
            b_right = nums2[j] if j < n else float("inf")

            if a_left > b_right:
                high = i - 1
            elif b_left > a_right:
                low = i + 1
            else:
                lower = max(a_left, b_left)
                if (m + n) % 2:
                    return float(lower)
                return (lower + min(a_right, b_right)) / 2
        raise ValueError("Expected sorted arrays")
