class Solution:
    
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key = lambda x: x[0])

        start1 = intervals[0][0]
        end1 = intervals[0][1]
        count = 0

        for i in range(1, len(intervals)):
            start2 = intervals[i][0]
            end2 = intervals[i][1]

            if end1 > start2:

                count += 1

                start1 = max(start1, start2)
                end1 = min(end1, end2)

            else:
                start1 = start2
                end1 = end2

        return count

Object = Solution()

print(Object.eraseOverlapIntervals([[1,2],[2,3],[3,4],[1,3]]))  # Output: 1
print(Object.eraseOverlapIntervals([[1,2],[1,2],[1,2]]))        # Output: 2 
print(Object.eraseOverlapIntervals([[1,2],[2,3]]))              # Output: 0



