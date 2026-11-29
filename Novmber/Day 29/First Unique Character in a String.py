def firstUniqChar(s):
    for i in range(len(s)):
        count=0
        for j in range(len(s)):
            if s[i]==s[j]:
                count+=1

        if count==1:
            return i
    return -1
s="leetcode"
print firstUniqChar(s)
time complexity: O(n**2)

def firstUniqChar(s):
    count=[0]*26
    for i in range(len(s)):
        count[ord(s[i])-ord('a')]+=1
    for i in range(len(s)):
        if count[ord(s[i])-ord('a')]==1:
            return i
    return -1
s="leetcode"
print firstUniqChar(s)
