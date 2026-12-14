nums = [12, 12, 15, 12,24,45,66,66,7,24,7,45,66,7,24,45]
def single_n2(nums):
    k = 0
    for i in range(32):
        q = 0
        for n in nums:
            if (n>> i) & 1:
                q += 1
        if q % 3:
            k |= (1 << i)
    if k >= (1 << 31):
        k -= (1 << 32)
    return k
print(single_n2(nums))