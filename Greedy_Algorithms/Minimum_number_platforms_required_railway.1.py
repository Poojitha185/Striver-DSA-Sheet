#Time Complexity: O(N log N), because both arrays are sorted, and the two-pointer scan takes linear time.
#Space Complexity: O(1) extra space, if sorting is done in place.

#Sort the arrival array so trains are processed in the order they reach the station. This makes it easy to know the next train that may need a platform. Sort the departure array so the earliest platform-freeing time is always visible. This helps decide whether an existing platform can be reused.
#Keep two pointers: one for arrivals and one for departures. These pointers compare the next arrival with the earliest pending departure.
#If the next arrival time is less than or equal to the next departure time, increase the current platform count because this train cannot reuse that still-occupied platform.  Otherwise, decrease the current platform count because a train has departed before the next arrival, freeing one platform.
#Track the largest current platform count during the sweep. That largest value is the answer because it represents the busiest moment at the station.

def minimum_platforms(arr,dep):
    maxcnt=0
    i=0
    j=0
    arr.sort()
    dep.sort()
    cnt=0
    while(i<len(arr)):
        if arr[i]<=dep[j]:
            cnt+=1
            i+=1
        else:
            cnt-=1
            j+=1
        maxcnt=max(maxcnt,cnt)
    return maxcnt

arri=list(map(int,input("Enter the arrival times: ").split(",")))
dep=list(map(int,input("Enter the departure times: ").split(",")))
print("The minimum number of platforms required is:",minimum_platforms(arri,dep))