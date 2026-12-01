#Time Complexity (TC): O(n)
  #- The outer while loop traverses the intervals.
  #- The inner while loop checks subsequent overlapping intervals.
  #- Although there are nested loops, i only moves forward and never revisits an interval.
  #- Therefore, each interval is processed at most once.

#Space Complexity (SC): O(n)
  #- res stores the merged intervals.
  #- In the worst case, no intervals overlap, so all n intervals are stored.

#This complexity assumes the intervals are already sorted by starting point. If they are not sorted, you need to sort them first, making TC O(n log n).
#works only for intervals sorted by starting point. 

def merge_overlapping_intervals(intervals):
    cnt = 0
    i = 0
    res = []
    while i < len(intervals) - 1:
        new_interval = [-1] * 2
        if intervals[i][1] >= intervals[i+1][0]:
            new_interval[0] = min(intervals[i][0], intervals[i+1][0])
            new_interval[1] = max(intervals[i][1], intervals[i+1][1])
            i += 2
            while i < len(intervals) and new_interval[1] >= intervals[i][0]:
                new_interval[1] = max(new_interval[1], intervals[i][1])
                i += 1
            res.append(new_interval)
        elif intervals[i][0] >= intervals[i+1][1]:
            new_interval[0] = min(intervals[i][0], intervals[i+1][0])
            new_interval[1] = max(intervals[i][1], intervals[i+1][1])
            i += 2
            while i < len(intervals) and new_interval[1] >= intervals[i][0]:
                new_interval[1] = max(new_interval[1], intervals[i][1])
                i += 1
            res.append(new_interval)
        else:
            res.append(intervals[i])
            i += 1
    if i < len(intervals):
        res.append(intervals[i])
    return res

import ast
intervals = ast.literal_eval(input("Enter intervals: ")) 
print("The intervals after merging the overlapping intervals are:", merge_overlapping_intervals(intervals))