class Solution:
    def isPalindrome(self, x: int) -> bool:
        s=str(x)
        left,right=0,len(s)-1
        while left<right:
            if s[left]!=s[right]:
                return False
            left+=1
            right-=1
        return True
    
sol = Solution()
number = 121
result = sol.isPalindrome(number)
print(result)