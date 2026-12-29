class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        """

        global_min = prices[0]
        max_profit = 0

        for i in range(1, len(prices)):

            diff = prices[i] - global_min

            if diff > 0:
                max_profit = max(max_profit, diff)
            
            global_min = min(global_min, prices[i])



        return max_profit
        