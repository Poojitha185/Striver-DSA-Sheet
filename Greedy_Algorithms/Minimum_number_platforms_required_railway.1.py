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