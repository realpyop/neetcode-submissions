# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # Global binary to keep check as we go through tree
        self.balanced = True

        # Look for height of tree, if difference is greater than 1 that mean it not balance
        def dfs(node):
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)
            
            if abs(left - right) > 1:
                self.balanced = False
            
            height = 1 + max(left, right)
            return height
        
        dfs(root)
        return self.balanced