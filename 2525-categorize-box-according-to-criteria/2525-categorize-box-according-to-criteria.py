class Solution(object):
    def categorizeBox(self, length, width, height, mass):
        category = []

        if length >= 10**4 or width >= 10**4 or height >= 10**4 or length*width*height >= 10**9:
            category.append("Bulky")
        if mass >= 100:
            category.append("Heavy")
        if category == ["Bulky","Heavy"]:
          return "Both"
        elif category == ["Heavy"]:
          return "Heavy"
        elif category ==["Bulky"]:
          return "Bulky"
        else:
          return "Neither"