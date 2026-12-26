# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # DFS keep going left then we start subtracting K till == 0 that mean we found it 
        self.count = k
        self.res = 0

        def dfs(node):
            if not node:
                return
            
            dfs(node.left)
            if self.count == 0:
                return
            self.count -= 1
            if self.count == 0:
                self.res = node.val
            dfs(node.right)
            return
        
        dfs(root)
        return self.res
