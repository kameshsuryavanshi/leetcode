import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Calculate LCMs for pairs and triplet
        ab = (a * b) // math.gcd(a, b)
        ac = (a * c) // math.gcd(a, c)
        bc = (b * c) // math.gcd(b, c)
        abc = (a * bc) // math.gcd(a, bc)
        
        def count(x: int) -> int:
            return (x // a + x // b + x // c 
                    - x // ab - x // ac - x // bc 
                    + x // abc)
        
        # Binary search for the smallest x where count(x) >= n
        left, right = 1, 2 * 10**9
        while left < right:
            mid = (left + right) // 2
            if count(mid) < n:
                left = mid + 1
            else:
                right = mid
        return left   