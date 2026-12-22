class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        m=0
        sum=0
        for x in gain:
            sum+=x
            m=max(m,sum)
        return m