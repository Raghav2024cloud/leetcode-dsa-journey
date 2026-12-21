class Solution(object):
    def reverse(self, x):
       
       if x<0:
        sign = -1
       else:
        sign = 1
       if x<0:
        limit = 2**31
       else:
        limit = 2**31-1
       rev =0
       digit = 0
       x = abs(x)
       while x>0:
         digit = x%10
         if rev >(limit-digit)//10:
            return 0
            
         rev = rev*10+digit
         x = x//10

       return rev*sign 
