# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        l1=head
        l2=head.next

        while l2 and l2.next:
            l1=l1.next
            l2=l2.next.next

        secondhalf=l1.next
        l1.next=None

        prev=None
        while secondhalf:
            beside=secondhalf.next
            secondhalf.next=prev
            prev=secondhalf
            secondhalf=beside
        
        first=head
        second=prev

        while second:
            temp1=first.next
            temp2=second.next
            first.next=second
            second.next=temp1
            first=temp1
            second=temp2
        




        