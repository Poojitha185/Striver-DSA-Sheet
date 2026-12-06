

def candy(ratings):
    n=len(ratings)
    left=[0]*n
    left[0]=1

    for i in range(1,n):
        if ratings[i]>ratings[i-1]:
            left[i]=left[i-1]+1
        else:
            left[i]=1

    sum=max(1,left[n-1])
    cur=1
    right=1
    for i in range(n-2,-1,-1):
        if ratings[i]>ratings[i+1]:
            cur=right+1
        else:
            cur=1
        right=cur
        sum+=max(left[i],cur)
    return sum

ratings=list(map(int,input("enter the ratings: ").split(',')))
print("The absolute minimum number of candies needed to distribute to satisfy all conditions:", candy(ratings))