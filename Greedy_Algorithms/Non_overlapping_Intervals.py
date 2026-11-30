def non_overlapping_intervals(intervals):
    intervals.sort(key=lambda x: x[1])
    cnt = 0
    end = intervals[0][1]
    for i in range(1, len(intervals)):
        if intervals[i][0] < end:
            cnt += 1
        else:
            end = intervals[i][1]
    return cnt

import ast
intervals = ast.literal_eval(input("Enter intervals: "))
print("Minimum Number of intervals to remove:", non_overlapping_intervals(intervals))