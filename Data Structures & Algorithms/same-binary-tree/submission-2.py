# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Global variable to check 
        self.same = True

        def dfs(node_p, node_q):
            if not node_p and not node_q:
                return
            if node_p and not node_q:
                self.same = False
                return
            if node_q and not node_p:
                self.same = False
                return
            
            dfs(node_p.left, node_q.left)
            dfs(node_p.right, node_q.right)
            if node_p.val != node_q.val:
                self.same = False

            return 

        dfs(p, q)
        return self.same