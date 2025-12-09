def create_node(value):
    return {"value":value, "next":None}

def print_linked_list(node):
    while node:
        print(node["value"], end="")
        if node["next"]: print("->", end="")
        node = node["next"]


if __name__ == "__main__":
    head = create_node("HEAD")
    n1 = create_node("First value")
    n2 = create_node("Second value")
    n3 = create_node("Third value")

    head["next"] = n1
    n1["next"] = n2
    n2["next"] = n3

    print_linked_list(head)

