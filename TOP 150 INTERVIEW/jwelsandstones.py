class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:

        jewel_set = set(jewels)
        count = 0    
        for i in stones:
            if i in jewel_set:
                count += 1      
        return count
sol=Solution()
jewels = "aA"
stones = "aAAbbbb"
result = sol.numJewelsInStones(jewels, stones)
print(f"Number of jewels in stones: {result}")
