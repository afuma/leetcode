class Solution(object):

    def basic(self, c):
        if c=="I": return 1
        if c=="V": return 5
        if c=="X": return 10
        if c=="L": return 50
        if c=="C": return 100
        if c=="D": return 500
        if c=="M": return 1000

    def p(self, c, d):
        # I can be placed before V (5) and X (10) to make 4 and 9. 
        if c=="I":
            if d=="V": return 4
            elif d=="X": return 9
        # X can be placed before L (50) and C (100) to make 40 and 90. 
        if c=="X":
            if d=="L": return 40
            elif d=="C": return 90
        # C can be placed before D (500) and M (1000) to make 400 and 900.
        if c=="C":
            if d=="D": return 400
            elif d=="M": return 900
        return self.basic(c)

    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        tab = [1, 5, 10, 50, 100, 500, 1000]
        num = 0
        result = 0
        for i in range(len(s)-1):
            num = self.p(s[i], s[i+1])
            if not (num in tab): continue
            print("Le nombre actuel est: " + str(num))
            result += num
        print(result)

sol = Solution()
sol.romanToInt("MCMXCIV")
