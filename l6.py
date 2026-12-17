class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float('inf')
        max_profit = 0
        
        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price
                
        return max_profit

# Driver code to test and print output
solver = Solution()
test_prices = [7, 1, 5, 3, 6, 4]
result = solver.maxProfit(test_prices)
print(f"Input: {test_prices} -> Output: {result}")
