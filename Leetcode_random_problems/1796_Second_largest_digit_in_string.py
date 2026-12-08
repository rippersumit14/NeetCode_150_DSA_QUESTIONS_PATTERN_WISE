"""

Code
Testcase
Testcase
Test Result
1796. Second-Largest Digit in a String
Easy
Topics
premium lock icon
Companies
Hint
Given an alphanumeric string s, return the second-largest numerical digit that appears in s, or -1 if it does not exist.

An alphanumeric string is a string consisting of lowercase English letters and digits.



Example 1:

Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second-largest digit is 2.
Example 2:

Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second-largest digit.


Constraints:

1 <= s.length <= 500
s consists of only lowercase English letters and digits.
"""

#Unoptimized_way
def secondHighest(s: str) -> int:
        # Unoptimized way
        # Creating a stack to only enter the digits
        stack = []
        for i in s:
            if i.isdigit():
                stack.append(i)

        int_stack = [int(x) for x in stack]

        first_max = float('-inf')
        second_max = float('-inf')

        for num in int_stack:
            if num > first_max:
                second_max = first_max
                first_max = num
            elif second_max < num < first_max:
                second_max = num

        # Return -1 instead of None if no second_max exists
        return second_max if second_max != float('-inf') else -1

        # Time Complexity: O(n)
        # Space Complexity: O(n) (because of stack and int_stack)


print(secondHighest("ssf312rf2"))


#Optimized way
def Second_highest_optimized(s: str) -> int:
    first_max = -1
    second_max = -1

    for ch in s:
        if ch.isdigit():
            num = int(ch)
            if num > first_max:
                second_max = first_max
                first_max = num
            elif second_max < num < first_max:
                second_max = num

    return second_max

print(Second_highest_optimized("234jbn23k4b234jb"))
#Time complexity O(n)
#Space complexity O(1)




















