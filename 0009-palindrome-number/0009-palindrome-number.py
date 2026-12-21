class Solution(object):
    def isPalindrome(self, x):
       if x<0:
         return False
       else:
          
          limit = 2**31 -1
       rev = 0
       digit =0
       x = abs(x)
       orginal = x 
       while x>0:
         digit = x%10
         if rev >(limit-digit)//10:
           return False
         rev = rev*10+digit
         x = x//10
       if rev == orginal:
         return True     
       else:
         return False