class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        resInt = []
        
        for i in range(len(intervals)):
            newInt = []
            if newInterval[1] < intervals[i][0]:
                resInt.append(newInterval)
                return resInt + intervals[i:]
            elif newInterval[0] > intervals[i][1]:
                resInt.append(intervals[i])
            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]
        
        resInt.append(newInterval)

        return resInt