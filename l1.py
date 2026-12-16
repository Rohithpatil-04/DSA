def two_sum(nums, target):
  seen = {}

  for i, num in enumerate(nums):
    complement = target - num

    if complement in seen:
      return [seen[complement], i]

    seen[num] = i

  return []


# Input values
nums = [2, 7, 11, 15]
target = 9

# Run and print output
result = two_sum(nums, target)
print("Input:", nums, "| Target:", target)
print("Output:", result)
