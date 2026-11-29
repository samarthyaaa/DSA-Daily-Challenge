def maxVowel(s,k):
    count=0
    max_count=0
    for i in range(k):
        if s[i] in "aeiou":
            count+=1
    max_count=count
    for i in range(k,len(s)):
        if s[i-k] in "aeiou":
            count-=1
        if s[i] in "aeiou":
            count+=1
        max_count=max(max_count,count)
    return max_count
time complexity: O(n)

Brute:
def maxVowels(s,k):
    max_count=0
    for i in range(len(s)-k+1):
        count=0
        for j in range(i,i+k):
            if s[j] in "aeiou":
                count+=1
        if count>max_count:
            max_count=count
    return max_count
s="abciiidef"
Time:O(n*k)
k=3
print maxVowels(s,k)
