# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
    # 1) Find node on tree that has the same as subRoot
        if not root:    # No match
            return False
        if self.isSameTree(root, subRoot): # Does tree match from root
            return True
        
        # Look left and right
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    # 2) Do same tree algorithm
    def isSameTree(self, p, q) -> bool:
        self.same = True
        def dfs(node_p, node_q):
            if not self.same:
                return
            if not node_p and not node_q:
                return
            if not node_p or not node_q:
                self.same = False
                return
            if node_p.val != node_q.val:
                self.same = False
                return
            dfs(node_p.left, node_q.left)
            dfs(node_p.right, node_q.right)
        dfs(p, q)
        return self.same