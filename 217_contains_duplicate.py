"This is a sliding window problem"


def containsDuplicate(nums) -> bool:
    hashset = set()
    for n in nums:
        if n in hashset:
            return True
        hashset.add(n)
    return False


print(containsDuplicate([1, 2, 3, 4, 6]))
