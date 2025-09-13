# Problem9: Return all possible subsets of a list of unique elements.

def subsets(nums):
    result = [[]]
    for num in nums:
        new_subsets = [subset + [num] for subset in result]
        result.extend(new_subsets)
    return result

print(subsets([1,2,3]))
