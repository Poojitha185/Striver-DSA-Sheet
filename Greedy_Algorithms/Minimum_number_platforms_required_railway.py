#Time Complexity: O(N2), because for every arrival time, all trains are scanned.
#Space Complexity: O(1), because constant space is used.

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