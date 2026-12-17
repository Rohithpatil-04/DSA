class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {")": "(", "}": "{", "]": "["}
        
        for char in s:
            if char in mapping:
                top = stack.pop() if stack else '#'
                if mapping[char] != top:
                    return False
            else:
                stack.append(char)
                
        return not stack

# Driver code to test and print output
solver = Solution()
test_str = "()[]{}"
result = solver.isValid(test_str)
print(f"Input: '{test_str}' -> Output: {result}")
