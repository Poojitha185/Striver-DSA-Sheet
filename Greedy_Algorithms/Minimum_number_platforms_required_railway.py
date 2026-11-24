#Time Complexity: O(N2), because for every arrival time, all trains are scanned.
#Space Complexity: O(1), because constant space is used.

#Start with minimumPlatforms as 0. This will store the highest number of trains found at the station at the same time.
#Pick each arrival time one by one. This is done because platform demand can increase only when a new train arrives.
#For the chosen arrival time, scan all trains and count how many trains are present at that exact time.
#A train is present if its arrival time is less than or equal to the chosen time, and its departure time is greater than or equal to the chosen time.
#Update minimumPlatforms with the largest count found so far because the station must be ready for the busiest moment.

def minimum_platforms(arr,dep):
    maxcnt=0
    for i in range(len(arr)):
        cnt=1
        for j in range(i+1,len(arr)):
            if ( arr[j] <= arr[i] and dep[j] >= arr[i]) or ( arr[j] >= arr[i] and arr[j] <= dep[i]):
                cnt+=1
        maxcnt=max(maxcnt,cnt)
    return maxcnt
    
arri=list(map(int,input("Enter the arrival times: ").split(",")))
dep=list(map(int,input("Enter the departure times: ").split(",")))
print("The minimum number of platforms required is:",minimum_platforms(arri,dep))