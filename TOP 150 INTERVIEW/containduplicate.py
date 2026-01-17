class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(nums)!=len(set(nums))
sol = Solution()
result = sol.containsDuplicate([1,2,3,1])
print(f"Result: {result}")