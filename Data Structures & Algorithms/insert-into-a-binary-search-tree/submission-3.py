# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        
        def helper(node):
            if node is not None:
                if val>node.val:
                    if node.right:
                        helper(node.right)
                    else:
                        new=TreeNode(val)
                        node.right=new
                elif val<node.val:
                    if node.left:
                        helper(node.left)
                    else:
                        new=TreeNode(val)
                        node.left=new

        if root is None:
            return TreeNode(val)
        else:
            helper(root)
            return root