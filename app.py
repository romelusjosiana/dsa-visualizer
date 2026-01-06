import streamlit as st
from collections import deque

st.set_page_config(page_title="DSA Visualizer (Python)", layout="wide")

st.title("DSA Visualizer (Python-only)")
st.caption(
    "Interactive demo of core data structures with Big-O labels: Array, Stack, Queue, Linked List, Hash Table, Graph, Tree (BST)."
)

# ===========================
# DATA STRUCTURES
# ===========================

# ---- Linked List ----
class LLNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_head(self, value):
        self.head = LLNode(value, self.head)

    def append_tail(self, value):
        new_node = LLNode(value)
        if self.head is None:
            self.head = new_node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = new_node

    def remove_head(self) -> bool:
        if self.head is None:
            return False
        self.head = self.head.next
        return True

    def remove_value(self, target) -> bool:
        if self.head is None:
            return False
        if self.head.value == target:
            self.head = self.head.next
            return True

        prev = self.head
        cur = self.head.next
        while cur is not None:
            if cur.value == target:
                prev.next = cur.next
                return True
            prev = cur
            cur = cur.next
        return False

    def to_list(self):
        out = []
        cur = self.head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out


# ---- Binary Search Tree (BST) ----
class BSTNode:
    def __init__(self, value: int):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, value: int) -> None:
        if self.root is None:
            self.root = BSTNode(value)
            return

        cur = self.root
        while True:
            if value < cur.value:
                if cur.left is None:
                    cur.left = BSTNode(value)
                    return
                cur = cur.left
            elif value > cur.value:
                if cur.right is None:
                    cur.right = BSTNode(value)
                    return
                cur = cur.right
            else:
                # ignore duplicates
                return

    def contains(self, value: int) -> bool:
        cur = self.root
        while cur is not None:
            if value < cur.value:
                cur = cur.left
            elif value > cur.value:
                cur = cur.right
            else:
                return True
        return False

    def inorder(self):
        out = []

        def dfs(node):
            if node is None:
                return
            dfs(node.left)
            out.append(node.value)
            dfs(node.right)

        dfs(self.root)
        return out

    def preorder(self):
        out = []

        def dfs(node):
            if node is None:
                return
            out.append(node.value)
            dfs(node.left)
            dfs(node.right)

        dfs(self.root)
        return out

    def postorder(self):
        out = []

        def dfs(node):
            if node is None:
                return
            dfs(node.left)
            dfs(node.right)
            out.append(node.value)

        dfs(self.root)
        return out


# ===========================
# SESSION STATE INITIALIZATION
# ===========================
def ensure_state():
    if "array" not in st.session_state:
        st.session_state.array = []
    if "stack" not in st.session_state:
        st.session_state.stack = []
    if "queue" not in st.session_state:
        st.session_state.queue = deque()
    if "linked_list" not in st.session_state:
        st.session_state.linked_list = LinkedList()
    if "hash_table" not in st.session_state:
        st.session_state.hash_table = {}
    if "graph" not in st.session_state:
        st.session_state.graph = {}  # adjacency list: {vertex: [neighbors]}
    if "bst" not in st.session_state:
        st.session_state.bst = BST()
    if "bst_last_output" not in st.session_state:
        st.session_state.bst_last_output = None


def reset_all():
    st.session_state.array = []
    st.session_state.stack = []
    st.session_state.queue = deque()
    st.session_state.linked_list = LinkedList()
    st.session_state.hash_table = {}
    st.session_state.graph = {}
    st.session_state.bst = BST()
    st.session_state.bst_last_output = None


ensure_state()

topbar = st.columns([1, 6, 1])
with topbar[0]:
    if st.button("Reset All", type="primary"):
        reset_all()
with topbar[1]:
    st.write("")
with topbar[2]:
    st.write("")

st.divider()

# ===========================
# HELPERS
# ===========================
def render_list_as_chain(values):
    if not values:
        st.info("Empty")
        return
    st.write(" → ".join(map(str, values)) + " → None")


def graph_add_vertex(v: str):
    if v not in st.session_state.graph:
        st.session_state.graph[v] = []


def graph_add_edge(v1: str, v2: str, undirected: bool = True):
    graph_add_vertex(v1)
    graph_add_vertex(v2)
    if v2 not in st.session_state.graph[v1]:
        st.session_state.graph[v1].append(v2)
    if undirected and v1 not in st.session_state.graph[v2]:
        st.session_state.graph[v2].append(v1)


def bfs(start: str):
    if start not in st.session_state.graph:
        return []
    visited = set()
    order = []
    q = deque([start])
    while q:
        node = q.popleft()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for nb in st.session_state.graph.get(node, []):
            if nb not in visited:
                q.append(nb)
    return order


def dfs(start: str):
    if start not in st.session_state.graph:
        return []
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # push neighbors in reverse for a more intuitive left-to-right order
        neighbors = st.session_state.graph.get(node, [])
        for nb in reversed(neighbors):
            if nb not in visited:
                stack.append(nb)
    return order


# ===========================
# UI: TABS
# ===========================
tabs = st.tabs(
    [
        "Array",
        "Stack",
        "Queue",
        "Linked List",
        "Hash Table",
        "Graph",
        "Tree (BST)",
    ]
)

# ---------------------------
# ARRAY TAB
# ---------------------------
with tabs[0]:
    st.subheader("Array (Python list)")
    st.write("Indexed (random) access; order matters.")

    colL, colR = st.columns([2, 3])

    with colL:
        array_value = st.text_input("Value to add", key="array_value")
        if st.button("Add (append)", key="array_add_btn"):
            v = array_value.strip()
            if v:
                st.session_state.array.append(v)
            else:
                st.warning("Enter a value.")
        st.caption("Append: **O(1)** amortized")

        array_index = st.number_input("Index to remove", min_value=0, step=1, key="array_index")
        if st.button("Remove by index", key="array_remove_btn"):
            try:
                st.session_state.array.pop(int(array_index))
            except (IndexError, ValueError):
                st.error("Invalid index.")
        st.caption("Remove by index: **O(n)** (shift elements)")

        st.caption("Access by index (arr[i]): **O(1)**")

    with colR:
        st.markdown("**Array contents**")
        if not st.session_state.array:
            st.info("Array is empty")
        else:
            for i, item in enumerate(st.session_state.array):
                st.write(f"[{i}] → {item}")

# ---------------------------
# STACK TAB
# ---------------------------
with tabs[1]:
    st.subheader("Stack (LIFO)")
    st.write("Last In, First Out — operations at the top.")

    colL, colR = st.columns([2, 3])
    with colL:
        stack_value = st.text_input("Value", key="stack_value")
        b1, b2, b3 = st.columns(3)

        with b1:
            if st.button("Push", key="stack_push_btn"):
                v = stack_value.strip()
                if v:
                    st.session_state.stack.append(v)
                else:
                    st.warning("Enter a value.")
            st.caption("Push: **O(1)**")

        with b2:
            if st.button("Pop", key="stack_pop_btn"):
                if st.session_state.stack:
                    st.session_state.stack.pop()
                else:
                    st.error("Stack underflow (empty).")
            st.caption("Pop: **O(1)**")

        with b3:
            if st.button("Peek", key="stack_peek_btn"):
                if st.session_state.stack:
                    st.success(f"Top: {st.session_state.stack[-1]}")
                else:
                    st.error("Stack is empty.")
            st.caption("Peek: **O(1)**")

    with colR:
        st.markdown("**Stack contents**  \nTop → Bottom")
        if not st.session_state.stack:
            st.info("Stack is empty")
        else:
            for item in reversed(st.session_state.stack):
                st.write(f"• {item}")

# ---------------------------
# QUEUE TAB
# ---------------------------
with tabs[2]:
    st.subheader("Queue (FIFO)")
    st.write("First In, First Out — enqueue rear, dequeue front. Implemented with deque.")

    colL, colR = st.columns([2, 3])
    with colL:
        queue_value = st.text_input("Value", key="queue_value")
        b1, b2, b3 = st.columns(3)

        with b1:
            if st.button("Enqueue", key="queue_enqueue_btn"):
                v = queue_value.strip()
                if v:
                    st.session_state.queue.append(v)
                else:
                    st.warning("Enter a value.")
            st.caption("Enqueue: **O(1)**")

        with b2:
            if st.button("Dequeue", key="queue_dequeue_btn"):
                if st.session_state.queue:
                    st.session_state.queue.popleft()
                else:
                    st.error("Queue underflow (empty).")
            st.caption("Dequeue: **O(1)**")

        with b3:
            if st.button("Peek Front", key="queue_peek_btn"):
                if st.session_state.queue:
                    st.success(f"Front: {st.session_state.queue[0]}")
                else:
                    st.error("Queue is empty.")
            st.caption("Peek: **O(1)**")

    with colR:
        st.markdown("**Queue contents**  \nFront → Rear")
        if not st.session_state.queue:
            st.info("Queue is empty")
        else:
            st.write(" | ".join(map(str, list(st.session_state.queue))))

# ---------------------------
# LINKED LIST TAB
# ---------------------------
with tabs[3]:
    st.subheader("Linked List (Singly)")
    st.write("Nodes connected by pointers; no indexing.")

    colL, colR = st.columns([2, 3])
    with colL:
        ll_value = st.text_input("Value", key="ll_value")

        b1, b2 = st.columns(2)
        with b1:
            if st.button("Insert at Head", key="ll_insert_head_btn"):
                v = ll_value.strip()
                if v:
                    st.session_state.linked_list.insert_head(v)
                else:
                    st.warning("Enter a value.")
            st.caption("Insert head: **O(1)**")

        with b2:
            if st.button("Append at Tail", key="ll_append_tail_btn"):
                v = ll_value.strip()
                if v:
                    st.session_state.linked_list.append_tail(v)
                else:
                    st.warning("Enter a value.")
            st.caption("Append tail: **O(n)** (traverse)")

        r1, r2 = st.columns(2)
        with r1:
            if st.button("Remove Head", key="ll_remove_head_btn"):
                ok = st.session_state.linked_list.remove_head()
                if not ok:
                    st.error("Linked list is empty.")
            st.caption("Remove head: **O(1)**")

        with r2:
            if st.button("Remove Value", key="ll_remove_value_btn"):
                v = ll_value.strip()
                if v:
                    ok = st.session_state.linked_list.remove_value(v)
                    if not ok:
                        st.error("Value not found (or list empty).")
                else:
                    st.warning("Type the value to remove.")
            st.caption("Remove by value: **O(n)** (search)")

    with colR:
        st.markdown("**Linked List contents**  \nHead → … → None")
        values = st.session_state.linked_list.to_list()
        if not values:
            st.info("Linked List is empty")
        else:
            render_list_as_chain(values)

# ---------------------------
# HASH TABLE TAB
# ---------------------------
with tabs[4]:
    st.subheader("Hash Table (Python dict)")
    st.write("Key → value mapping using hashing (average-case constant time).")

    colL, colR = st.columns([2, 3])
    with colL:
        ht_key = st.text_input("Key", key="ht_key")
        ht_value = st.text_input("Value", key="ht_value")

        b1, b2, b3 = st.columns(3)

        with b1:
            if st.button("Put (set)", key="ht_put_btn"):
                k = ht_key.strip()
                if k:
                    st.session_state.hash_table[k] = ht_value
                else:
                    st.warning("Key is required.")
            st.caption("Insert/Update: **O(1)** avg")

        with b2:
            if st.button("Get (lookup)", key="ht_get_btn"):
                k = ht_key.strip()
                if k:
                    if k in st.session_state.hash_table:
                        st.success(f"Value: {st.session_state.hash_table[k]}")
                    else:
                        st.error("Key not found.")
                else:
                    st.warning("Key is required.")
            st.caption("Lookup: **O(1)** avg")

        with b3:
            if st.button("Delete", key="ht_delete_btn"):
                k = ht_key.strip()
                if k:
                    if k in st.session_state.hash_table:
                        del st.session_state.hash_table[k]
                    else:
                        st.error("Key not found.")
                else:
                    st.warning("Key is required.")
            st.caption("Delete: **O(1)** avg")

        st.caption("Worst-case can degrade to **O(n)** with heavy collisions (rare in practice).")

    with colR:
        st.markdown("**Hash Table contents**")
        if not st.session_state.hash_table:
            st.info("Hash table is empty")
        else:
            # show in stable order for readability
            for k in sorted(st.session_state.hash_table.keys(), key=str):
                st.write(f"{k} → {st.session_state.hash_table[k]}")

# ---------------------------
# GRAPH TAB
# ---------------------------
with tabs[5]:
    st.subheader("Graph (Adjacency List)")
    st.write("Vertices + edges. This demo uses an adjacency list (dictionary of neighbors).")

    colL, colR = st.columns([2, 3])

    with colL:
        g_v1 = st.text_input("Vertex 1", key="g_v1")
        g_v2 = st.text_input("Vertex 2", key="g_v2")
        undirected = st.checkbox("Undirected graph", value=True)

        b1, b2, b3 = st.columns(3)
        with b1:
            if st.button("Add Vertex", key="g_add_vertex_btn"):
                v = g_v1.strip()
                if v:
                    graph_add_vertex(v)
                else:
                    st.warning("Enter Vertex 1.")
            st.caption("Add vertex: **O(1)**")

        with b2:
            if st.button("Add Edge", key="g_add_edge_btn"):
                v1 = g_v1.strip()
                v2 = g_v2.strip()
                if v1 and v2:
                    graph_add_edge(v1, v2, undirected=undirected)
                else:
                    st.warning("Enter both vertices.")
            st.caption("Add edge: **O(1)** avg")

        with b3:
            if st.button("Clear Graph", key="g_clear_btn"):
                st.session_state.graph = {}
            st.caption("Clear: **O(V+E)** to rebuild (conceptual)")

        st.divider()

        start = st.text_input("Traversal start vertex", key="g_start")
        t1, t2 = st.columns(2)
        with t1:
            if st.button("BFS", key="g_bfs_btn"):
                s = start.strip()
                if s:
                    order = bfs(s)
                    if order:
                        st.success(" → ".join(order))
                    else:
                        st.error("Start vertex not found (or graph empty).")
                else:
                    st.warning("Enter a start vertex.")
            st.caption("BFS: **O(V + E)**")

        with t2:
            if st.button("DFS", key="g_dfs_btn"):
                s = start.strip()
                if s:
                    order = dfs(s)
                    if order:
                        st.success(" → ".join(order))
                    else:
                        st.error("Start vertex not found (or graph empty).")
                else:
                    st.warning("Enter a start vertex.")
            st.caption("DFS: **O(V + E)**")

    with colR:
        st.markdown("**Adjacency list**")
        if not st.session_state.graph:
            st.info("Graph is empty")
        else:
            # display neighbors sorted for readability
            for node in sorted(st.session_state.graph.keys(), key=str):
                neighbors = st.session_state.graph[node]
                st.write(f"{node} → {sorted(neighbors, key=str)}")

# ---------------------------
# TREE (BST) TAB
# ---------------------------
with tabs[6]:
    st.subheader("Tree (Binary Search Tree — BST)")
    st.write("BST invariant: left < node < right. Uses integers for clarity.")
    st.caption("Average-case insert/search: **O(log n)**; worst-case (unbalanced): **O(n)**.")

    colL, colR = st.columns([2, 3])
    with colL:
        bst_value = st.text_input("Integer value", key="bst_value")

        b1, b2, b3 = st.columns(3)
        with b1:
            if st.button("Insert", key="bst_insert_btn"):
                try:
                    v = int(bst_value.strip())
                    st.session_state.bst.insert(v)
                except ValueError:
                    st.warning("Enter a valid integer.")
            st.caption("Insert: **O(log n)** avg, **O(n)** worst")

        with b2:
            if st.button("Search", key="bst_search_btn"):
                try:
                    v = int(bst_value.strip())
                    if st.session_state.bst.contains(v):
                        st.success(f"{v} is in the tree.")
                    else:
                        st.error(f"{v} is not in the tree.")
                except ValueError:
                    st.warning("Enter a valid integer.")
            st.caption("Search: **O(log n)** avg, **O(n)** worst")

        st.divider()
        t1, t2, t3 = st.columns(3)
        with t1:
            if st.button("Inorder", key="bst_inorder_btn"):
                st.session_state.bst_last_output = ("Inorder (sorted)", st.session_state.bst.inorder())
            st.caption("Inorder: **O(n)**")

        with t2:
            if st.button("Preorder", key="bst_preorder_btn"):
                st.session_state.bst_last_output = ("Preorder", st.session_state.bst.preorder())
            st.caption("Preorder: **O(n)**")

        with t3:
            if st.button("Postorder", key="bst_postorder_btn"):
                st.session_state.bst_last_output = ("Postorder", st.session_state.bst.postorder())
            st.caption("Postorder: **O(n)**")

    with colR:
        st.markdown("**Traversals output**")
        if st.session_state.bst_last_output is None:
            st.info("Run a traversal to see output.")
        else:
            name, data = st.session_state.bst_last_output
            st.write(name)
            st.write(data)

        st.markdown("**Tree contents (inorder / sorted view)**")
        vals = st.session_state.bst.inorder()
        if not vals:
            st.info("Tree is empty")
        else:
            st.write(" → ".join(map(str, vals)))
