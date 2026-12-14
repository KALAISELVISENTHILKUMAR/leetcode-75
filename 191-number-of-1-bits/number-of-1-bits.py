class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        c=0
        for x in str(bin(n)):
            if x=='1':
                c+=1
        return c