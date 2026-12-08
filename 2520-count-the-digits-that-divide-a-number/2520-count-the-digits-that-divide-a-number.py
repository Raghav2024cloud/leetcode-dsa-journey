class Solution(object):
    def countDigits(self, num):
        count = 0
        nums = num
        while nums!=0 :
            digit = nums%10
            nums = nums//10
            if num % digit == 0:
              count+=1
        return count