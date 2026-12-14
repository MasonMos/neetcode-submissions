class Solution:
    def climbStairs(self, n: int) -> int:
        memo = n * [-1]
        def steps(step):
            if step >= n:
                return step == n
            if memo[step] != -1:
                return memo[step]
            memo[step] = steps(step + 1) + steps(step + 2)
            return memo[step]
        
        return steps(0)
