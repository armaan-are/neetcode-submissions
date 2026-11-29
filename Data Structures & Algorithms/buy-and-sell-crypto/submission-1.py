class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        left = 0
        right = 1
        while right < len(prices) -1:
            testPrice = prices[right] - prices[left]
            if testPrice > maxProfit:
                maxProfit = testPrice
            if prices[right] < prices[left]:
                left += 1
            right += 1
        return maxProfit