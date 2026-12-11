class Solution(object):
    def runningSum(self, nums):
       output= []
       n=len(nums)
       sum = 0 
       for i in range (0,n):
         sum += nums[i]
         output.append(sum)
       return output
         
       
         
