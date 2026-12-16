def contains_duplicate(nums):
  seen = set()

  for num in nums:
    if num in seen:
      return True
    seen.add(num)

  return False


# Input values
nums = [1, 2, 3, 1]

# Run and print output
print("Input:", nums)
print("Output:", contains_duplicate(nums))
