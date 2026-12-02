#Time Complexity: O(N log N). Sorting the array requires O(N log N) operations. The subsequent array traversal loop visits every single item exactly once, executing in strictly linear O(N) time, which makes sorting the absolute bottleneck.
#Space Complexity: O(N). Auxiliary memory is allocated to build and safely hold the final merged result array before returning it to the caller.

def merge_overlapping_intervals(intervals):
    if len(intervals) <= 1:
            return intervals
        # Sort intervals based on start times
    intervals.sort(key=lambda x: x[0])
    result = []
    for interval in intervals:
            # If result is empty or current interval does not overlap with the last one
            if not result or result[-1][1] < interval[0]:
                result.append(interval)
            # If there is an overlap, merge by updating the end time of the last interval
            else:
                result[-1][1] = max(result[-1][1], interval[1])
                
    return result

import ast
intervals = ast.literal_eval(input("Enter intervals:")) 
print("The intervals after merging the overlapping intervals are:", merge_overlapping_intervals(intervals))