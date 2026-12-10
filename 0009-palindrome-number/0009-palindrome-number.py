class Solution(object):
    def isPalindrome(self, x):
       count =0
       s = str(x)
       n = len(s)
       for i in range(n):
          if s[i] ==s [n-i-1]:
            count+=1
          else:
            return False
       if n ==0 or n==1:
        return True
       if count == n:
            return True
