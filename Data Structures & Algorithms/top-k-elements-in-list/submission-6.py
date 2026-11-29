class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        arr = []

        for num in nums:
            if num not in hashMap:
                hashMap[num] = 1
            else:
                hashMap[num] += 1
        
        numbers = sorted(list(hashMap), key=hashMap.get, reverse=True)
        for i in range(k):
            arr.append(numbers[i])
        
        return arr