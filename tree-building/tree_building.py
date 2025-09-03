
class Record:
    def __init__(self, record_id, parent_id):
        self.record_id = record_id
        self.parent_id = parent_id


class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.children: list[Node] = []

def BuildTree(records: list[Record]) -> Node | None:
    root = None
    records.sort(key=lambda x: x.record_id)
    ordered_id = [i.record_id for i in records]
    # if records:
        # if ordered_id[-1] != len(ordered_id) - 1:
            # raise ValueError('broken tree')
        # if ordered_id[0] != 0:
            # raise ValueError('root has to start with 0')
        # if records[0].parent_id != 0:
            # raise ValueError("Node parent_id should be smaller than it's record_id.")

    parent_nodes: dict[int, Node] = {}

    for record in records:
        if record in parent_nodes.keys():
            raise ValueError("Record id is invalid or out of order.")
        elif not root:
            if record.record_id != 0:
                raise ValueError("Record id is invalid or out of order.")
            if record.parent_id != 0:
                raise ValueError("Node parent_id should be smaller than it's record_id.")
            else:
                root = Node(record.record_id)
                parent_nodes[0] = root
        else:
            if record.record_id < record.parent_id and record.record_id != 0: 
                raise ValueError("Node parent_id should be smaller than it's record_id.")
            if record.parent_id == record.record_id:
                raise ValueError("Only root should have equal record and parent id.")
            if record.record_id >= len(records):
                raise ValueError("Record id is invalid or out of order.")
            else:
                node = Node(record.record_id)
                parent_nodes[record.record_id] = node
                parent_nodes[record.parent_id].children.append(node)
            

    return root

