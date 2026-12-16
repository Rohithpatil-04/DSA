def first_uniq_char(s):
  count = {}  # Stores {character: frequency}

  # Step 1: Count every character
  for char in s:
    count[char] = count.get(char, 0) + 1

  # Step 2: Find the first character with a count of 1
  for i, char in enumerate(s):
    if count[char] == 1:
      return i

  return -1


# Input values
s = "loveleetcode"

# Run and print output
print("Input:", s)
print("Output:", first_uniq_char(s))
