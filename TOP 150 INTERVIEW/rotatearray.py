class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n=len(nums)
        k%=n
        nums[:]=nums[-k:]+nums[:-k]
        return nums
sol = Solution()
lst=[1,2,3,4,5,6,7]
rotated = sol.rotate(lst, 3)
print(f"Rotated list: {rotated}")