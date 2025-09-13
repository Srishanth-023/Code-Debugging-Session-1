# Problem2: Return the second largest unique number in the list.

def second_largest(nums):
    nums = list(set(nums))
    nums.sort()
    if len(nums) < 2:
        return None
    return nums[-2]

print(second_largest([4, 1, 7, 7, 3]))
print(second_largest([1, 1, 1]))
print(second_largest([5, 3, 9, 1, 6]))
