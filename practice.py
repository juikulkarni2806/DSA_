def longest_unique_substring(s: str) -> tuple[int, str]:
  char_index = {}
  left = 0
  max_length = 0
  longest_sub = ""

  for right, char in enumerate(s):
    # If the character is already in the current window, shrink from the left
    if char in char_index and char_index[char] >= left:
      left = char_index[char] + 1

    # Update the latest index of the character
    char_index[char] = right

    # Calculate current window size and update max if needed
    current_length = right - left + 1
    if current_length > max_length:
      max_length = current_length
      longest_sub = s[left : right + 1]

  return max_length, longest_sub


# Test cases
print(longest_unique_substring("abcabcbb"))  # Output: (3, 'abc')
print(longest_unique_substring("bbbbb"))  # Output: (1, 'b')
print(longest_unique_substring("pwwkew"))  # Output: (3, 'wke')
