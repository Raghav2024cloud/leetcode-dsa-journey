class Solution(object):
    def reverseString(self, s):
        
        n = len(s)
        k = len(s)-1
        for i in range(n//2):
            s[i],s[k]=s[k],s[i]
            k-=1
        return s
