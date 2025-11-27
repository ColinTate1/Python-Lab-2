class Node:
    def __init__(self, value):
        self.value = value
        self.right = None
        self.left = None

    def insert(self, value):
        if self.value != value:
            if value > self.value:
                if self.right is None:
                    self.right = Node(value)
                else:
                    self.right.insert(value)
            elif value < self.value:
                if self.left is None:
                    self.left = Node(value)
                else:
                    self.left.insert(value)

    def depth_traversal(self, node):
        items = []
        if node:
            items.append(node.value)
            items = items + self.depth_traversal(node.left)
            items = items + self.depth_traversal(node.right)
        return items

    def breadth_first(self, node):
        items = []
        if node:
            items = items + self.breadth_first(node.left)
            items.append(node.value)
            items = items + self.breadth_first(node.right)
        return items


node = Node(10)
node.insert(5)
node.insert(25)
node.insert(12)
node.insert(33)
node.insert(18)

print('Depth first order: {}'.format(node.depth_traversal(node)))
print('Breadth first order: {}'.format(node.breadth_first(node)))
