
def sortirov(nums):
    n = len(nums)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if int(nums[j]) > int(nums[j + 1]):
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break
    return nums

my_list = ['9', '7', '1', 5, 11]
print(sortirov(my_list))

