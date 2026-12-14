nums = [45, 111, 73, 111, 68, 93, 45, 68, 73]
def single_n(nums):
    k = 0
    for n in nums:
        k = k ^ n
    return k
print(single_n(nums))