class Solution(object):
    def moveZeroes(self, nums):
          k = 0
          for i in range (len(nums)):
            if nums[i] == 0:
              continue
            else:
               nums[k],nums[i]=nums[i],nums[k]
               k+=1
           
          return nums
        