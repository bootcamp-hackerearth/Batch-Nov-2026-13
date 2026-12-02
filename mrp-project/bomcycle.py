
from collections import defaultdict


def check_bom_cycle(bom_lines):

    children = defaultdict(list)

    for line in bom_lines:
        children[line.parent_item].append(line.child_item)

    visiting = set()
    visited = set()

    def visit(item_id):

        if item_id in visiting:
            return True

        if item_id in visited:
            return False

        visiting.add(item_id)

        for child in children[item_id]:
            if visit(child):
                return True

        visiting.remove(item_id)
        visited.add(item_id)

        return False

    # FIX: Use list(children) instead of children
    for item_id in list(children.keys()):
        if visit(item_id):
            return True

    return False


def validate_bom(bom_lines):

    if check_bom_cycle(bom_lines):
        raise ValueError("BOM cycle detected")


def calculate_low_level_codes(items, bom_lines):

    validate_bom(bom_lines)

    children = defaultdict(list)
    child_ids = set()

    for line in bom_lines:
        children[line.parent_item].append(line.child_item)
        child_ids.add(line.child_item)

    roots = [
        item_id for item_id in items
        if item_id not in child_ids
    ]

    levels = {
        item_id: 0 for item_id in items
    }

    def assign(parent, level):

        for child in children[parent]:
            levels[child] = max(
                levels.get(child, 0),
                level + 1
            )

            assign(child, level + 1)

    for root in roots:
        assign(root, 0)

    for item_id, item in items.items():
        item.low_level_code = levels.get(item_id, 0)

    return levels
