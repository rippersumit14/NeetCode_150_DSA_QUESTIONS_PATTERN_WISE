"""
Given an array nums, return true if the array was originally sorted in non-decreasing order, then rotated some number of positions (including zero). Otherwise, return false.

There may be duplicates in the original array.

Note: An array A rotated by x positions results in an array B of the same length such that B[i] == A[(i+x) % A.length] for every valid index i.



Example 1:

Input: nums = [3,4,5,1,2]
Output: true
Explanation: [1,2,3,4,5] is the original sorted array.
You can rotate the array by x = 2 positions to begin on the element of value 3: [3,4,5,1,2].
Example 2:

Input: nums = [2,1,3,4]
Output: false
Explanation: There is no sorted array once rotated that can make nums.
Example 3:

Input: nums = [1,2,3]
Output: true
Explanation: [1,2,3] is the original sorted array.
You can rotate the array by x = 0 positions (i.e. no rotation) to make nums.


Constraints:

1 <= nums.length <= 100
1 <= nums[i] <= 100

Seen this question in a real interview before?
1/6
"""

def Check_if_array_is_Sorted_and_Rotated_unoptimized(nums: []):
    #Unoptimized way
    n = len(nums)
    sorted_nums = sorted(nums)

    #Every possible rotation (0 to n-1)
    for i in range(n):
        rotated = nums[i:] + nums[:i]
        if rotated == sorted_nums:
            return True

    return False
    #Time complexity o(n^2)
    #Space complexity o(n)

print(Check_if_array_is_Sorted_and_Rotated_unoptimized([1,2,4,5,2,2]))

def Check_if_array_is_sorted_and_rotated_optimized(nums: []):
    n = len(nums)
    drops = 0

    for i in range(n):
        #Compare current element with the next element in circular order
        #(i+1) % n wraps the last index back to index 0
        if nums[i] > nums[(i+1) % n]:
            drops += 1

        if drops > 1:
            return False
        #More than 1 drop means the array cannot be sorted and rotated


    return True
#Time complexity o(n)
#Space complexity o(1)


print(Check_if_array_is_sorted_and_rotated_optimized([1,2,3]))


























































