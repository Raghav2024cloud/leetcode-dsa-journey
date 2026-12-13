class Solution(object):
    def generate(self, numRows):
        res=[]
        for i in range(0,numRows):
           current=[]
           for j in range(0,i+1):
            if j == 0 or j == i:
              current.append(1)
            else:
                current.append(res[i-1][j-1] + res[i-1][j])
           res.append(current)

        return res