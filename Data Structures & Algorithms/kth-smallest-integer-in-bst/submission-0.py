# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        sorted_arr = []
        
        def dfs(node):

            if node.left:
                result = dfs(node.left)
                if result is not None:
                    return result
            sorted_arr.append(node.val)
            if len(sorted_arr) == k:
                return sorted_arr[-1]
            if node.right: 
                result = dfs(node.right)
                if result is not None:
                    return result
        
        return dfs(root)

