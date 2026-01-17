class Solution:
    def reverseWords(self, s: str) -> str:
        words=s.split()
        words.reverse()
        return ' '.join(words)
sol = Solution()
input_str="the sky is blue"
reversed_str = sol.reverseWords(input_str)
print(f"Reversed string: '{reversed_str}'")