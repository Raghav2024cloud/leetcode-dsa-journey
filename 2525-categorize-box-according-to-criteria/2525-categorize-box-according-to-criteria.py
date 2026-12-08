class Solution(object):
    def categorizeBox(self, length, width, height, mass):
        category = []

        Heavy = False
        Bulky = False

        if length>=10**4 or width>=10**4 or height>= 10**4 or length*width*height >= 10**9:
             Bulky = True
        if mass >= 100 :
             Heavy = True
        if Heavy and Bulky :
            return "Both"
        elif Heavy :
            return "Heavy"
        elif Bulky : 
            return "Bulky"
        else :
            return "Neither"