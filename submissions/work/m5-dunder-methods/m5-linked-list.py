
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Add a node at the end
    def append(self, value):
        new = Node(value)

        if self.head is None:
            self.head = new
            return

        node = self.head

        while node.next is not None:
            node = node.next

        node.next = new

    # Count the number of nodes
    def __len__(self):
        count = 0
        node = self.head

        while node is not None:
            count += 1
            node = node.next

        return count

    # Iterate through the linked list
    def __iter__(self):
        node = self.head

        while node is not None:
            yield node.value
            node = node.next

    # Check whether a value exists
    def __contains__(self, value):
        for v in self:
            if v == value:
                return True
        return False

    # Display the linked list
    def __repr__(self):
        if self.head is None:
            return "empty"

        values = []
        for v in self:
            values.append(str(v))

        return " -> ".join(values)


lst = LinkedList()

print(lst)

for v in [1, 2, 3]:
    lst.append(v)

print(lst)
print(len(lst), 2 in lst, 9 in lst)
print([v * 10 for v in lst])
