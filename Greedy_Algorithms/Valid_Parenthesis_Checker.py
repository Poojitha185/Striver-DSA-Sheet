# TC: O(3^n) - Three recursive choices for every '*'
# SC: O(n) - Recursion stack space

# Recursion Approach:
# Maintain cnt to track unmatched opening brackets.
# If cnt becomes negative, return False (more closing brackets).
# If the string is completely traversed, check whether cnt == 0.
# If character is '(', increment cnt. If character is ')', decrement cnt.
# If character is '*', explore three possibilities:
#       a) Treat '*' as '(' -> cnt + 1
#       b) Treat '*' as ')' -> cnt - 1
#       c) Treat '*' as empty -> cnt unchanged
# Use OR to check whether any one possibility gives a valid string.

def is_valid(s,ind,cnt):
    if cnt<0:
        return False
    if ind==len(s):
        return(cnt==0)
    
    if s[ind]=='(':
        return is_valid(s,ind+1,cnt+1)
    if s[ind]==')':
        return is_valid(s,ind+1,cnt-1)
    
    return( is_valid(s,ind+1,cnt+1) or is_valid(s,ind+1,cnt-1) or is_valid(s,ind+1,cnt) )

s=input("enter the string: ")
print(is_valid(s,0,0))