# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Both nodes are empty: this branch matches
        if not p and not q:
            return True

        # Only one node is empty, or values differ: trees do not match
        if not p or not q or p.val != q.val:
            return False

        # Both left and right subtrees must match
        return self.isSameTree(p.left, q.left) and self.isSameTree(
            p.right, q.right
        )
