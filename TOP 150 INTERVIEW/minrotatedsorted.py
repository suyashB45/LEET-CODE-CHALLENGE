class Solution:
    def findMin(self, nums: list[int]) -> int:
        nums.sort()
        return nums[0]
sol=Solution()
nums = [3,4,5,1,2]
result = sol.findMin(nums)
print(f"Minimum element: {result}")
        