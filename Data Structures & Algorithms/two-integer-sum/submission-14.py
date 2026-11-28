class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}

        for index in range(len(nums)):
            diff = target - nums[index]
            if diff in hashMap:
                return [hashMap[diff], index]
            hashMap[nums[index]] = index
        
        return 
 