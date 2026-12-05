class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        max_profit = 0

        for right in range(len(prices)):
            if prices[left] > prices[right]:
                left = right
                right += 1
            else:
                curr_profit = prices[right] - prices[left]
                max_profit = max(max_profit, curr_profit)

        return max_profit