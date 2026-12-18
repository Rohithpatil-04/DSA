class Solution:

    def reverseBits(self, n: int) -> int:
        res = 0
        for _ in range(32):
            res = (res << 1) | (n & 1)
            n >>= 1
        return res


if __name__ == "__main__":
    sol = Solution()

    # Example 1: 43261596 (00000010100101000001111010011100)
    n1 = 0b00000010100101000001111010011100
    ans1 = sol.reverseBits(n1)
    print(f"Input:  {n1} ({n1:032b})")
    print(f"Output: {ans1} ({ans1:032b})\n")  # Expected: 964176192

    # Example 2: 4294967293 (11111111111111111111111111111101)
    n2 = 0b11111111111111111111111111111101
    ans2 = sol.reverseBits(n2)
    print(f"Input:  {n2} ({n2:032b})")
    print(f"Output: {ans2} ({ans2:032b})")  # Expected: 3221225471
