class Solution:
    def rob(self, nums: List[int]) -> int:
        firstHouse = nums[:-1]
        lastHouse = nums[1:]
        firstcache = [-1] * len(firstHouse)
        lastcache = [-1] * len(lastHouse)

        def dfs(i, cache, house):
            if len(nums) == 1:
                return nums[0]
            if i >= len(house):
                return 0  
            if cache[i] != -1:
                return cache[i]
            cache[i] = max(house[i] + dfs(i + 2, cache, house), dfs(i + 1, cache, house))

            return cache[i]
        
        return max(dfs(0, firstcache, firstHouse), dfs(0, lastcache, lastHouse))