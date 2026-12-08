class Solution(object):
    def subtractProductAndSum(self, n):
        Sum = 0 
        product = 1
        while n !=0 :
            digit = n%10
            n = n//10
            Sum +=digit
            product = product*digit
        result = product - Sum
        return result