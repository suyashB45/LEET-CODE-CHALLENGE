class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        return haystack.find(needle)
    
sol = Solution()
haystack = "hello"
needle = "ll"
result = sol.strStr(haystack, needle)
print(f"First occurrence of '{needle}' in '{haystack}': {result}")