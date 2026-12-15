# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        while list1 and list2: #while both are non empty
            if list1.val < list2.val:
                # insert list1 node
                tail.next = list1
                list1 = list1.next
            else:
                # insert list2 node
                tail.next = list2
                list2 = list2.next
            tail = tail.next # updated in both cases

        # edge cases
        if list1: # if list1 is still nonnull
            tail.next = list1 # add rest of list1 to dummy
        elif list2: # if list2 is not nonnull
            tail.next = list2 # append rest of list2 to dummy                   

        return dummy.next
        
