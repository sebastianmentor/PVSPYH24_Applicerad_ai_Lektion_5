class Node:
    def __init__(self, value):
        self.value = value
        self.count = 0
        self.left = None
        self.right = None

def insert_value(node:Node, value):
    if node.value == value:
        node.count += 1

    elif node.value < value:
        if node.right:
            insert_value(node.right, value)
        else:
            node.right = Node(value)

    else:
        if node.left:
            insert_value(node.left, value)
        else:
            node.left = Node(value)


def get_hight(node: Node|None):
    if not node: return 0
    return max(get_hight(node.left) + 1, get_hight(node.right) + 1)


def print_tree(node:Node, hight:int):
    if node.right:
        print_tree(node.right, hight-1)
    print(f"{node.value:>{hight*4}}")
    if node.left:
        print_tree(node.left, hight-1)


if __name__ == "__main__":
    num = int(input("Enter number"))
    root = Node(num)
    while True:
        try:
            num = input("Enter number")
            if num == "q": break
            num = int(num)
        except ValueError("NOOB"):
            ...
        else:
            insert_value(root, num)


    hight = get_hight(root) 
    print("hight =", hight)
    print_tree(root, hight-1)
                
