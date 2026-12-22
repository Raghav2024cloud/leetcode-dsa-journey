class Solution(object):
    def checkPerfectNumber(self, num):
        sum = 0
        orginal = num
        i =1
        while i*i<=num:
            if num%i == 0:
                if i != num:
                  sum+=i
                  if num/i !=num:
                    sum+=(num/i)
           
            i+=1
        if orginal == sum:
            return True
        else:
            return False 
                
