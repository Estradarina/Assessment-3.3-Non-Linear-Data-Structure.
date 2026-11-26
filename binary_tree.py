from collections import deque

def get_name():
    name = input("Enter your 7-letter last name [ESTRADA]: ").strip().upper()
    if not name:
        name = "ESTRADA"
    if len(name) != 7 or not name.isalpha():
        raise ValueError("Please enter exactly 7 letters (example: ESTRADA).")
    return name

def tree_traversals(name):
    # Binary tree layout:
    #             name[0]
    #           /        \
    #       name[1]     name[2]
    #       /   \        /   \
    #   name[3] name[4] name[5] name[6]
    root = {
        "value": name[0],
        "left": {
            "value": name[1],
            "left": {"value": name[3], "left": None, "right": None},
            "right": {"value": name[4], "left": None, "right": None},
        },
        "right": {
            "value": name[2],
            "left": {"value": name[5], "left": None, "right": None},
            "right": {"value": name[6], "left": None, "right": None},
        },
    }

    def preorder(node):
        if node is None:
            return []
        return [node["value"]] + preorder(node["left"]) + preorder(node["right"])

    def inorder(node):
        if node is None:
            return []
        return inorder(node["left"]) + [node["value"]] + inorder(node["right"])

    def postorder(node):
        if node is None:
            return []
        return postorder(node["left"]) + postorder(node["right"]) + [node["value"]]

    queue = deque([root])
    bfs = []
    while queue:
        node = queue.popleft()
        bfs.append(node["value"])
        if node["left"] is not None:
            queue.append(node["left"])
        if node["right"] is not None:
            queue.append(node["right"])

    return root, bfs, preorder(root), inorder(root), postorder(root)

def main():
    try:
        name = get_name()
    except ValueError as error:
        print(error)
        return

    root, bfs, preorder, inorder, postorder = tree_traversals(name)
    print("\nBINARY TREE (level order)")
    print(f"              {name[0]}")
    print(f"           /       \\")
    print(f"          {name[1]}         {name[2]}")
    print(f"        /  \\       /  \\")
    print(f"       {name[3]}    {name[4]}      {name[5]}    {name[6]}")

    print("\nBFS (Breadth-First Search):", " -> ".join(bfs))
    print("DFS / PREORDER:", " -> ".join(preorder))
    print("INORDER:", " -> ".join(inorder))
    print("POSTORDER:", " -> ".join(postorder))

if __name__ == "__main__":
    main()
