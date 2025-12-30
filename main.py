tree_adj = {1: None, 2: 1,3: 1,4: 2,5: 2,6: 3}

def adj_to_nested(adj):
    nested = {}
    counter = 1

    def build(node):
        nonlocal counter

        nested[node] = {"lft": counter}
        counter += 1

        for child, parent in adj.items():
            if parent == node:
                build(child)

        nested[node]["rgt"] = counter
        counter += 1

    for node, parent in adj.items():
        if parent is None:
            build(node)

    return nested

def nested_to_adj(nested):
    adj = {}

    nodes = sorted(nested.items(), key=lambda x: x[1]["lft"])

    for i, (node, value) in enumerate(nodes):
        parent = None

        for j in range(i - 1, -1, -1):
            prev_node, prev_value = nodes[j]
            if prev_value["lft"] < value["lft"] and prev_value["rgt"] > value["rgt"]:
                parent = prev_node
                break

        adj[node] = parent

    return adj

nested_tree = adj_to_nested(tree_adj)
print("Nested Set:")
for k, v in nested_tree.items():
    print(k, v)

print("\nВосстановленный Adjacency List:")
restored_adj = nested_to_adj(nested_tree)
for k, v in restored_adj.items():
    print(k, v)
