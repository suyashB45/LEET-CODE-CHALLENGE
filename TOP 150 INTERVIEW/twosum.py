class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    # Returning in order [i, j] is standard
                    return [j,i]
    


sol = Solution()
result = sol.twoSum([2, 7, 11, 15], 9)
print(f"Indices: {result}")