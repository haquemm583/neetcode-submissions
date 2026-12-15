# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        if not p and not q:
            return True
        if p and not q:
            return False
        if q and not p:
            return False
        if q.val != p.val:
            return False
        
        left_tree_same = self.isSameTree(p.left, q.left)
        right_tree_same = self.isSameTree(p.right, q.right)

        if left_tree_same == True and right_tree_same == True:
            return True
        else:
            return False
