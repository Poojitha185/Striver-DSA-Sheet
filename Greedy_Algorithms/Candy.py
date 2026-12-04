#TC: O(3N)
#SC: O(2N)

def candy(ratings):
    n=len(ratings)
    left=[0]*n
    right=[0]*n
    left[0]=1
    for i in range(1,n):
        if ratings[i]>ratings[i-1]:
            left[i]=left[i-1]+1
        else:
            left[i]=1
    for i in range(n-2,-1,-1):
        if ratings[i]>ratings[i+1]:
            right[i]=right[i+1]+1
        else:
            right[i]=1
    sum=0
    for i in range(n):
        sum+=max(left[i],right[i])
    return sum
ratings=list(map(int,input("enter the ratings: ").split(',')))
print("The absolute minimum number of candies needed to distribute to satisfy all conditions:", candy(ratings))