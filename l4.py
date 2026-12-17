class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        s = str(x)
        return s == s[::-1]

# Driver code to test and print output
solver = Solution()
test_num = 121
result = solver.isPalindrome(test_num)
print(f"Input: {test_num} -> Output: {result}")
