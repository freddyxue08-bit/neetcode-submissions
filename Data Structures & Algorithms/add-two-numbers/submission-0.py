class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        total = dummy
        carry = 0
        while l1 is not None or l2 is not None or carry:
            s = carry
            # TODO 1: s = s + l1.val, and move l1      (only if l1 exists)
            if(l1 is not None):
                s+=l1.val
                l1=l1.next
            # TODO 2: s = s + l2.val, and move l2      (only if l2 exists)
            if(l2 is not None):
                s+=l2.val
                l2=l2.next
            total.next = ListNode(s % 10)
            total = total.next
            carry = s // 10
        return dummy.next  # TODO 3