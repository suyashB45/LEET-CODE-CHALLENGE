class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        for i in range(len(nums)):
            nums[i]=nums[i]*nums[i]
        return sorted(nums)
sol=Solution()
nums = [-4,-1,0,3,10]
result = sol.sortedSquares(nums)
print(f"Sorted squares: {result}")