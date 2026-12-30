# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        # if not head.next:
        #     return head

        # slow, fast = head, head.next
        
        # while fast and fast.next:
        #     slow = slow.next
        #     fast = fast.next.next
        
        # curr = slow
        # prev = None

        # while curr:
        #     next = curr.next
        #     curr.next = prev
        #     prev = curr
        #     curr = next

        # first, second = head, prev
        # # print(first.val, second.val)

        # # print("first")
        # # while first:
        # #     print(first.val, first.next)
        # #     first = first.next
        
        # # print("second")
        # # while second:
        # #     print(second.val, second.next)
        # #     second = second.next

        # # first, second = head, prev

        # i = 0
        # while first:
        #     if i % 2 == 0:
        #         node = first.next
        #         first.next = second
        #         first = node
        #     else:
        #         node = second.next
        #         second.next = first
        #         second = node
        #     i += 1
        # second.next = None
        # Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        slow, fast = head, head.next
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        curr = slow.next
        slow.next = None
        
        # print(curr)
        prev = None

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next

        first, second = head, prev
        while second:
            first_next, second_next = first.next, second.next
            first.next = second
            second.next = first_next
            first, second = first_next, second_next