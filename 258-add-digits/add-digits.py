class Solution:
    def addDigits(self, num: int) -> int:
        sum=0
        while num>9:
            while num>0:
                d=num%10
                sum+=d
                num//=10
            num=sum
            sum=0
        return num