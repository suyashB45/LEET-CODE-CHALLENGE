class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            a = list(str(x))
            b = a[::-1]
            b.pop(-1)
            c = -1 * int("".join(b))
        else:
            a = list(str(x))
            b = a[::-1]
            if b[0] == ['0']:      
                b.pop(0)
            c = int("".join(b)) 

        #  32-bit 
        if c < -2**31 or c > 2**31 - 1:
            return 0

        return c
sol=Solution()
x = 123
result = sol.reverse(x)
print(f"Reversed integer: {result}")
