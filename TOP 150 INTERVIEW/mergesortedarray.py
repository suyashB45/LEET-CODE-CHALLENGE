class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        a=len(nums1)-m
        for i in range(a):
            nums1.pop()
        nums1.extend(nums2)
        nums1.sort()

sol=Solution()
nums1 = [1,2,3,0,0,0]
m = 3
nums2 = [2,5,6]
n = 3
sol.merge(nums1, m, nums2, n)
print(f"Merged array: {nums1}")

        