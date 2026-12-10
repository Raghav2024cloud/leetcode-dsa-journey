class Solution(object):
    def isPalindrome(self, x):
     s = str(x)
     n =len(s)
     r=""
     while(n):
        r += s[n-1]
        n-=1
     if r==s:
        return True
     else:
        return False

       