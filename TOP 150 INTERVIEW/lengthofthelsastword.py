class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        a=s.split()
        b=a[-1]
        c=''.join(b)
        return len(c)
sol = Solution()
result = sol.lengthOfLastWord("Hello World")
print(f"Length of last word: {result}")
