class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price=prices[0]
        profit=0
        for x in prices[1:]:
            if x<min_price:
                min_price=x
            else:
                profit=max(x-min_price,profit)
        return profit