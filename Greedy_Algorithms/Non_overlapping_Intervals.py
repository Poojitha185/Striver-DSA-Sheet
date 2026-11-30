#Time Complexity: O(N log N). The absolute bottleneck of this algorithm is sorting the intervals based on their end times. The loop itself only visits each interval once, meaning it operates in linear O(N) time, but the overall time complexity is constrained by the initial sorting process.
#Space Complexity: O(1). We strictly use a couple of integer variables to track the end time and the removal count. Note that some built-in language sorting functions may secretly use O(log N) auxiliary stack space beneath the hood, but no dynamic data structures are allocated.

#The goal is to keep as many non-overlapping intervals as possible. If two candidate intervals are available, keeping the one that ends earlier is safer because it blocks less future time.
#Sorting by end time makes this greedy choice direct. The first interval is kept. After that, each interval is compared with the end time of the last kept interval. If its start time is smaller than that end time, it overlaps and must be removed. Otherwise, it can be kept, and the last kept end time is updated.
#This works because every kept interval ends as early as possible among the remaining choices, so future intervals get the best chance to fit.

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
intervals = ast.literal_eval(input("Enter intervals: "))     #it takes the input from the user in the form of a list of intervals and converts it into a Python list using ast.literal_eval() function. This allows the user to input intervals in a readable format, such as [[1,2],[2,3],[3,4]], and have them processed correctly by the program.
print("Minimum Number of intervals to remove:", non_overlapping_intervals(intervals))