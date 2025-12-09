def create_tree_node(value):
    return {"value":value, "children":[]}

def add_child_to_parent(child, parent):
    parent["children"].append(child)

def print_tree_rec(node, lvl=0):
    print(lvl*"\t", node["value"])
    lvl += 1
    for child in node["children"]:
        print_tree_rec(child, lvl)


def print_tree(root):
    if not root["children"]: print([]); return 

    print(root["value"])
    next_node = root
    while next_node:
        for child in next_node["children"]:
            print(child)
        
        next_node = next_node["children"][0]


        


if __name__ == "__main__":
    root = create_tree_node("ROOT")
    c1 = create_tree_node("Child 1")
    c2 = create_tree_node("Leaf root")
    c3 = create_tree_node("Child 3")
    c4 = create_tree_node("Child 4")
    c5 = create_tree_node("Child 5")
    c6 = create_tree_node("Child 6")
    l1 = create_tree_node("Leaf 1")
    l2 = create_tree_node("Leaf 2")
    l3 = create_tree_node("Leaf 3")

    add_child_to_parent(c1, root)
    add_child_to_parent(c2, root)
    add_child_to_parent(c3, root)
    add_child_to_parent(c4, c3)
    add_child_to_parent(c5, c3)
    add_child_to_parent(c6, c5)
    add_child_to_parent(l1, c1)
    add_child_to_parent(l2, c4)
    add_child_to_parent(l3, c6)

    print_tree_rec(root)