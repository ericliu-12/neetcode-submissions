class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        A, B = nums1, nums2
        if len(B) < len(A):
            A, B = B, A

        total, half = len(A) + len(B), (len(A) + len(B)) // 2
        l, r = 0, len(A) - 1
        
        while True:
            i = (l + r) // 2
            j = half - i - 2

            Aright = A[i] if i >= 0 else float("-infinity") # 3
            Aleft = A[i+1] if i + 1 < len(A) else float("infinity") # infinity
            Bright = B[j] if j >= 0 else float("-infinity") # -infinity
            Bleft = B[j+1] if j + 1 < len(B) else float("infinity") # 4

            if Aright <= Bleft and Bright <= Aleft:
                if total % 2 != 0:
                    return min(Aleft, Bleft)
                else:
                    return (max(Aright, Bright) + min(Aleft, Bleft)) / 2
            elif Aright > Bleft:
                r = i - 1
            else:
                l = i + 1