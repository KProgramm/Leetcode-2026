# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        prev = dummy
        #1: walk thru every node to find length
        length = 0
        while head:
            head = head.next
            length += 1

        #2: to remove the nth node from the end of the list:
        '''
        dummy - 1 - 2 - 3 - 4 - 5, n = 2. so remove 2nd node from the back, which is 4

        to remove 4, 3.next = 3.next.next
        so stop at 3. create a dummy node in the case that n = L

        dummy - 1 - 2 - 3 - 4, if n = 4, stop at 0 which is dummy. dummy.next = dummy.next.next
        
        
        '''

        stop_at = length-n

        for _ in range(stop_at):
            prev = prev.next
        prev.next = prev.next.next
        #3: return head (aka dummy)

        return dummy.next



