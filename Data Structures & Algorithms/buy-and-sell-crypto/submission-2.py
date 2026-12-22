class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        
        profit = 0
        for i in range(len(prices)-1):
            j = i + 1
            while j >= i and j < len(prices):
                
                if prices[j] < prices[i]:
                    pass
                elif profit < prices[j] - prices[i]:
                    profit = prices[j] - prices[i]

                j += 1

        return profit



                