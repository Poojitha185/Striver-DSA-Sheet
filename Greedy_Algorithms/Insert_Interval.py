#Time Complexity: O(N). The algorithm utilizes a single pointer that strictly moves forward. Every interval in the array is inspected exactly one time, resulting in an impeccably optimal linear execution.
#Space Complexity: O(N). We still physically require an auxiliary data structure to construct and securely hold the newly assembled schedule before returning it.

#The interval array is already sorted and non-overlapping. This structure makes it unnecessary to sort again. The final answer has three natural parts: intervals completely before the new interval, intervals that overlap with it, and intervals completely after it.
#All intervals ending before the new interval starts can be copied directly. All intervals starting before or at the new interval's end must be merged into the new interval. After that merged interval is placed, every remaining interval is already after it and can be copied directly.
#The key point is that the sorted order lets each interval be handled once

def insert_interval(intervals,new_interval):
    res=[]
    i=0
    n=len(intervals)
    while(i<n and intervals[i][1]<new_interval[0]):
        res.append(intervals[i])
        i+=1
    while(i<n and intervals[i][0]<=new_interval[1]):
        new_interval[0]=min(new_interval[0],intervals[i][0])
        new_interval[1]=max(new_interval[1],intervals[i][1])
        i+=1
    res.append(new_interval)
    while(i<n):
        res.append(intervals[i])
        i+=1
    return res

import ast
intervals=ast.literal_eval(input("enter intervals: ")) 
new_interval=ast.literal_eval(input("enter new interval: "))
print("the intervals after inserting the new interval are:",insert_interval(intervals,new_interval))