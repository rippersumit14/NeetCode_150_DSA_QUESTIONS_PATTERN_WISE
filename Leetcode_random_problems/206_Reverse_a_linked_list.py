"""Given the head of a singly linked list, reverse the list, and return the reversed list.

Example 1:
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]

Example 2:
Input: head = [1,2]
Output: [2,1]

Example 3:
Input: head = []
Output: []

Constraints:
The number of nodes in the list is the range [0, 5000].
-5000 <= Node.val <= 5000

Follow up: A linked list can be reversed either iteratively or recursively. Could you implement both?
"""


# Definition for singly-linked list (provided by LeetCode)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # Unoptimized way (using Stack)
    def reverseList(self, head):
        temp = head
        stack = []  # Storing the values of the linked list
        # Then will pop them in reverse order (LIFO)
        while temp is not None:
            stack.append(temp.val)
            temp = temp.next

        temp = head
        while temp is not None:
            e = stack.pop()
            temp.val = e  # Keep updating the value
            temp = temp.next

        return head
        # Time complexity => O(n)
        # Space complexity => O(n)

    # Optimized way (in-place pointer reversal)
    def reverseListOptimized(self, head):
        temp = head
        prev = None

        while temp is not None:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front

        return prev  # prev is the new head of the reversed list
        # Time complexity => O(n)
        # Space complexity => O(1)


# --- Helper functions for PyCharm testing ---
def build_linked_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    curr = head
    for val in values[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head


def print_linked_list(head):
    curr = head
    while curr:
        print(curr.val, end=" -> ")
        curr = curr.next
    print("None")


# --- Main execution ---
if __name__ == "__main__":
    sol = Solution()

    # Test 1: Unoptimized
    head1 = build_linked_list([1, 2, 3, 4, 5])
    print("Original List 1:")
    print_linked_list(head1)

    reversed_head = sol.reverseList(head1)
    print("Reversed List 1 (Unoptimized):")
    print_linked_list(reversed_head)

    print("-" * 30)

    # Test 2: Optimized
    head2 = build_linked_list([3, 1, 4, 5, 2])
    print("Original List 2:")
    print_linked_list(head2)

    optimized_reversed_head = sol.reverseListOptimized(head2)
    print("Reversed List 2 (Optimized):")
    print_linked_list(optimized_reversed_head)
