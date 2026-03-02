
class Node:
    def __init__(self,value,nxt=None):
        self.value = value
        self.next = nxt

def nth_to_last_aux(head:Node, k:int) -> Node:
    if head is None:
        return (None,1)
    if head.next is None:
        return (head.next,1)
    node = nth_to_last_aux(head.next,k)
    if node[1] == k:
       return (head.next, node[1]+1)
    if node[1]+1 == k:
        return (head, node[1]+1)
    else:
        return (node[0],node[1]+1)
    

def nth_to_last(head:Node,k:int):
    node = nth_to_last_aux(head,k)
    return node[0]
    