statement=input("Enter the statement:")
def longest(statement):
    longestsubstr=""
    substr=""
    for i in statement:
        if i not in 'aeiouAEIOU':
            substr+=i
        else:
            if len(substr)>len(longestsubstr):
                longestsubstr=substr
            substr=""
    if len(substr)>len(longestsubstr):
        longestsubstr=substr
    return longestsubstr
print(longest(statement))
