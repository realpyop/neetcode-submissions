# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # Edge case
        if not root:
            return True

        # global variable
        self.balanced = True
        
        # DFS fucntion to return height
        def dfs(node):
            if not node:
                return 0
            
            left_height = dfs(node.left)
            right_height = dfs(node.right)
            if abs(left_height - right_height) > 1:
                self.balanced = False
            
            height = 1 + max(left_height, right_height)
            return height
        
        dfs(root)
        return self.balanced