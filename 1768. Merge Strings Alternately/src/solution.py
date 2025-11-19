class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        result = ""
        i = 0
        len_word1 = len(word1)
        len_word2 = len(word2)
        length = max(len_word1, len_word2)
        while i < length:
            if i < len_word1:
                result += word1[i]
            if i < len_word2:
                result += word2[i]
            i+=1
        return result

sol = Solution()
sol.mergeAlternately("a", "b")
