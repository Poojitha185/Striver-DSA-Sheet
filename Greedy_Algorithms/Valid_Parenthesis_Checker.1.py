#TC: O(n) - Single pass through the string
#SC: O(1) - Constant space used for min and max counters

#Range approach
# 1. Maintain min and max to track the minimum and maximum possible
#    number of open parentheses.
# 2. '(' increases both min and max.
# 3. ')' decreases both min and max.
# 4. '*' can act as '(', ')' or an empty string, so decrease min
#    and increase max.
# 5. If min becomes negative, reset it to 0.
# 6. If max becomes negative, return False (invalid string).
# 7. At the end, if min == 0, return True; otherwise False.

def is_valid(s):
    min=0
    max=0
    for i in range(len(s)):
        if s[i]=='(':
            min=min+1
            max=max+1
        elif s[i]==')':
            min=min-1
            max=max-1
        else:
            min=min-1
            max=max+1

        if min<0:
            min=0
        if max<0:                    # max should not be negative(always positive), if it is then invalid return False
            return False
    return min==0

s=input("enter the string: ")
print(is_valid(s))