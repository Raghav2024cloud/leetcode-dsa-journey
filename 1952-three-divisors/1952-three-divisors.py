class Solution(object):
    def isThree(self, n):
        root = int(n**0.5)
        if root*root != n:
            return False
        if root<2:
            return False
        i=2
        while i*i<= root:
            if root%i == 0:
                return False
            
            i+=1

        return True