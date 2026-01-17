class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        while val in nums:
            nums.remove(val)
        return len(nums)

sol = Solution()
lst=[3,2,2,3]
length = sol.removeElement(lst, 3)
print(f"Modified list: {lst}")