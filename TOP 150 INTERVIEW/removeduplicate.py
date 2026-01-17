class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        unique=list(set(nums))
        nums[:len(unique)] = unique
        return len(unique)
        
sol = Solution()
lst=[1,1,2]
length = sol.removeDuplicates(lst)
print(f"Modified list: {length} ,{lst}")