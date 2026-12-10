class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        n=max(len(word1),len(word2))
        s=""
        for i in range(n):
            if i<len(word1):
                s+=word1[i]
            if i<len(word2):
                s+=word2[i]
        return s