class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        for i in range(len(nums)):
            if nums[i]==target:
                return True
        return False
        
sol=Solution()
nums = [2,5,6,0,0,1,2]
target = 0
result = sol.search(nums, target)
print(f"Result: {result}")