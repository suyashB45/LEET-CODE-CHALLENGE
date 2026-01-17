import math
class Solution:
    def myPow(self, x: float, n: int) -> float:
        return math.pow(x,n)

sol = Solution()
result = sol.myPow(2.00000, 10)
print(f"Result: {result}")