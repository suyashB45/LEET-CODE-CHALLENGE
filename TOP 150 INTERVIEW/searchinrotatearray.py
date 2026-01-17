class Solution:
    def search(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if nums[i]==target:
                return i
        return -1
        
sol=Solution()
nums = [4,5,6,7,0,1,2]
target = 0
result = sol.search(nums, target)
print(f"Result: {result}")