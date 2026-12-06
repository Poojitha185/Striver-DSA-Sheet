#TC: O(2N) for using 2 loops to traverse the ratings array. The first loop is used to fill the left array, and the second loop is used to calculate the sum of maximum values from both arrays.
#SC: O(N) for using one array of size N.

def candy(ratings):
    n=len(ratings)
    left=[0]*n
    left[0]=1

    for i in range(1,n):
        if ratings[i]>ratings[i-1]:
            left[i]=left[i-1]+1
        else:
            left[i]=1

    sum=max(1,left[n-1])              #sum is initialized with the last element of left array to avoid adding it twice in the next loop bcz cur starts with n-2 so we add it initailly to sum.
    cur=1
    right=1                           #instead of using a right array we can use a variable to store the current value of right array as we only need the last value of right array to calculate the sum.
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