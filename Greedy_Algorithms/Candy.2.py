# TC: O(N) - Each element is traversed at most a constant number of times.
# SC: O(1) - Only a fixed number of variables are used.

#Traverse the ratings using a single pointer.
# Count increasing slopes using peak.
# Count decreasing slopes using down.
# If the decreasing slope is longer, adjust the total using down - peak.
# Equal ratings do not require extra candies.

def minimum_sum(ratings):
    if len(ratings)==0:
     return 0
    sum=1
    i=1
    n=len(ratings)
    while(i<n):
       if(ratings[i]==ratings[i-1]):
           sum+=1
           i+=1
           continue
       peak=1
       while(i<n and ratings[i]>ratings[i-1]):
           peak+=1
           sum+=peak
           i+=1

       down=1
       while(i<n and ratings[i]<ratings[i-1]):
           down+=1
           sum+=down-1
           i+=1
       
       if(down>peak):
           sum+=down-peak
    return sum

ratings=list(map(int,input("enter the ratings: ").split(',')))
print("The absolute minimum number of candies needed to distribute to satisfy all conditions:", minimum_sum(ratings))