def find_single_number(nums):
    result = 0
    for num in nums:
        result ^= num  # XOR cancels out matching pairs
    return result

# Test cases
print(find_single_number([4, 1, 2, 1, 2]))  # Output: 4
print(find_single_number([7, 3, 5, 3, 7]))  # Output: 5
