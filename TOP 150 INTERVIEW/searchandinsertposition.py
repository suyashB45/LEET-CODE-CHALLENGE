class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if nums[i]>=target:
                return i
        return len(nums)
sol=Solution()
nums = [1,3,5,6]
target = 5
result = sol.searchInsert(nums, target)
print(f"Insert position: {result}")
