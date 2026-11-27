"""
Problem: 435. Non-overlapping Intervals
Difficulty: Medium
Pattern: Merge Intervals
Link: https://leetcode.com/problems/non-overlapping-intervals/

INTUITION:
Sort the intervals based on their starting points.
When two intervals overlap, we need to remove one of them.
To maximize the possibility of accommodating future intervals,
retain the interval that ends earlier.

GREEDY CHOICE:
If two intervals overlap, remove the interval with the larger
ending point.

This leaves more room for subsequent intervals and maximizes
the number of non-overlapping intervals retained.

APPROACH:

Sort intervals by their starting points.

Initialize the ending point using the first interval.

Traverse the remaining intervals.

If the current interval overlaps with the previous retained
interval, increment the removal count and retain the interval
with the smaller ending point.

Otherwise, update the ending point.

COMPLEXITY ANALYSIS:
Time Complexity: O(n log n)

Sorting: O(n log n)

Traversal: O(n)

Auxiliary Space Complexity: O(n) worst case

Python's sorting implementation may require O(n) auxiliary
memory.

The algorithm itself uses O(1) additional variables.
"""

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



