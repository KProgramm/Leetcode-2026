# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #so we're given list1, list2, and no head

        dummy = ListNode()
        tail = dummy

        while list1 and list2: #meaning while they're both not None
            if list1.val <= list2.val:
                #attach list1 node to result
                tail.next = list1
                list1 = list1.next
            else:
                #attach list2 node to result, since it's smaller
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        if not list1: #meaning if list1 doesnt have nodes left (append list2 nodes)
            tail.next = list2
        elif not list2: #meaning if list2 doesn't have nodes left
            tail.next = list1
        
        return dummy.next
            
