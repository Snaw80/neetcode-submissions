class Solution:
    def climbStairs(self, n: int) -> int:
        hm = {}

        def rec(i):
            if i > n:
                return 0

            if i == n:
                return 1            

            one_step = hm.get(i+1)
            if one_step is None:
                one_step = rec(i+1)

            two_step = hm.get(i+2)
            if two_step is None:
                two_step = rec(i+2)

            hm[i] = one_step + two_step
            return hm[i]
        
        return rec(0)