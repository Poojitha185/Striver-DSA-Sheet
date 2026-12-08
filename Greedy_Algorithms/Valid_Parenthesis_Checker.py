# TC: O(3^n) - Three recursive choices for every '*'
# SC: O(n) - Recursion stack space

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