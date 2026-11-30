Brute force:
def reversestring(s):
    arr=[]
    i=len(s)-1
    while i>=0:
        arr.append(s[i])
        i-=1
    return arr
Time complexity: O(n)
Optimal:
def reversestring(s):
    i=0
    j=len(s)-1
    while i<j:
        temp=s[i]
        s[i]=s[j]
        s[j]=temp
        i+=1
        j-=1


