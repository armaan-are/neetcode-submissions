class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        left = 0
        right = 1
        while right < len(prices):
            if prices[left] < prices[right]:
                maxProfit = prices[right] - prices[left]
            else:
                left += 1
            right += 1
        return maxProfit