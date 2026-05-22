N = int(input())
relations = []
for _ in range(N):
    parent, child = input().split()
    relations.append((parent, child))
target_name = input()

tree = {}
for parent, child in relations:
    if parent not in tree:
        tree[parent] = []
    tree[parent].append(child)


def count_descendants(name):
    """
    Рекурсивно считат количество потомков
    """
    if name not in tree or not tree[name]:
        return 0
    count = 0
    for child in tree[name]:
        count += 1
        count += count_descendants(child)
    return count


print(count_descendants(target_name))
