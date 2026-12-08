
"""
Given an array
Find the largest element in an array


nums = [1,2,3]
output = 3


*Without using the in_built function of Python
"""

#Finding the largest element
#Unoptimized way
def largest_element(nums:[]):
    nums.sort()
    maxy = 0
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] < nums[j]:
                maxy = nums[j]

    return maxy

print(largest_element(nums=[22,4,1,42,1,4,1]))
#Time complexity => o(n^2)
#Space complexity => o(1)


#Optimized way
def largest_element_optimized_way(nums:[]):
    nums.sort()
    maxy = 0
    i = 0
    for j in range(1, len(nums)):
        if nums[i] < nums[j]:
            maxy = nums[j]
        i += 1
    return maxy
print(largest_element_optimized_way(nums=[4,3,33,5,2,1]))

#Time complexity => o(n)
#Space complexity => o(1)





















