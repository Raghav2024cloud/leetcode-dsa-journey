class Solution(object):
    def isPalindrome(self, x):
     s = str(x)
     n =len(s)
     r=""
     for i in range(1,n+1):
        r += s[n-1]
        n-=1
     if r==s:
        return True
     else:
        return False

       