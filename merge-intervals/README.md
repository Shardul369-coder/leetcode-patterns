# 05. Merge Intervals

## 📌 Overview

The Merge Intervals pattern is used to solve problems involving overlapping or intersecting ranges.

The primary idea is to sort intervals and then process them sequentially to identify overlapping ranges and combine them when necessary.

## 🧠 Core Concepts

- Sorting intervals based on their starting points.
- Identifying overlapping and non-overlapping intervals.
- Merging intervals by maintaining the maximum ending point.
- Applying greedy strategies to interval-based problems.

## ⚙️ General Approach

1. Sort intervals based on their starting values.
2. Initialize a result list with the first interval.
3. Iterate through the remaining intervals.
4. Compare the current interval with the last interval in the result.
5. If they overlap, merge them by updating the ending value.
6. Otherwise, append the current interval to the result.

### Overlapping Condition

Two intervals overlap when:

```python
current_start <= last_end
```

### Merge Operation

```python
last_end = max(last_end, current_end)
```

## 📚 Problems

| # | Problem | LeetCode | Difficulty |
|---|---|---|---|
| 01 | Merge Intervals | [56](https://leetcode.com/problems/merge-intervals/) | Medium |
| 02 | Insert Interval | [57](https://leetcode.com/problems/insert-interval/) | Medium |
| 03 | Non-overlapping Intervals | [435](https://leetcode.com/problems/non-overlapping-intervals/) | Medium |
| 04 | Minimum Number of Arrows to Burst Balloons | [452](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium |
| 05 | Remove Covered Intervals | [1288](https://leetcode.com/problems/remove-covered-intervals/) | Medium |

## 🎯 Learning Objectives

By completing these problems, the goal is to understand:

- How sorting simplifies interval problems.
- How to detect and merge overlapping intervals.
- How greedy algorithms work with interval boundaries.
- How to minimize removals or operations using interval comparisons.
- How to identify variations of the Merge Intervals pattern.

## 📈 Progress Tracker

- [ ] 56. Merge Intervals
- [ ] 57. Insert Interval
- [ ] 435. Non-overlapping Intervals
- [ ] 452. Minimum Number of Arrows to Burst Balloons
- [ ] 1288. Remove Covered Intervals

**Total Problems:** 5

**Completed:** 0/5

---

*Pattern-based problem solving | Python | LeetCode*