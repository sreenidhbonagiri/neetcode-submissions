# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = 0
        self.dfs(root, k)
        return self.val

    def dfs(self, node, k):
        if not node or self.count == k:
            return 
        
        self.dfs(node.left, k)

        if self.count == k:
            return 
        
        self.count += 1

        if self.count == k:
            self.val = node.val

        self.dfs(node.right, k)
        



