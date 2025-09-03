class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data 
        self.left = left
        self.right = right 

    def __str__(self):
        return f'TreeNode(data={self.data}, left={self.left}, right={self.right})'

class BinarySearchTree:
    def __init__(self, tree_data):
        self.root: TreeNode | None = None
        self.data_sorted: list[int] = []
        for data_point in tree_data:
            if not self.root:
                self.root = TreeNode(data_point)
            else:
                descending = True
                current_node = self.root
                insert_node = TreeNode(data_point)
                while descending:
                    if int(data_point) <= int(current_node.data):
                        if not current_node.left:
                            current_node.left = insert_node
                            descending = False
                        else:
                            current_node = current_node.left
                    if int(data_point) > int(current_node.data):
                        if not current_node.right:
                            current_node.right = insert_node          
                            descending = False 
                        else:
                            current_node = current_node.right

    def data(self):
        return self.root

    def sorted_data(self):

        def sort_tree(current_node: TreeNode):
            if current_node:
                if current_node.left:
                    sort_tree(current_node.left)
                self.data_sorted.append(current_node.data)
                if current_node.right:
                    sort_tree(current_node.right)
                
                return
        
        sort_tree(self.root)
        return self.data_sorted


        



