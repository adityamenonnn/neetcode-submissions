class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        max_profit = 0

        for r in range(len(prices)):
            if prices[r]>prices[l]:
                max_profit = max(prices[r]-prices[l],max_profit)
            else:
                l=r
        return max_profit