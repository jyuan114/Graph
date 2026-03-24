import networkx as nx

class Graph:
    def __init__(self, directed=False):
        self._g = nx.Graph()

    def add_vertex(self, v):
        self._g.add_node(v)

    def add_edge(self, u, v, weight=1):
        self._g.add_edge(u, v, weight=weight)

    def vertices(self):
        return list(self._g.nodes)

    def edges(self):
        return list(self._g.edges(data=True))

    def neighbors(self, v):
        return list(self._g.neighbors(v))

    def to_networkx(self):
        return self._g
