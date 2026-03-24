from __future__ import annotations

from collections.abc import Mapping, Iterable, Hashable, Sequence


class Graph:
    def __init__(
        self,
        data: (
            Mapping[Hashable, Mapping[Hashable, float] | Iterable[Hashable]]
            | Iterable[Sequence[Hashable | float]]
            | None
        ) = None,
        *,
        adjacency_matrix: Sequence[Sequence[float]] | None = None,
        laplacian_matrix: Sequence[Sequence[float]] | None = None,
        edge_list: Iterable[Sequence[Hashable | float]] | None = None,
        vertex_labels: Sequence[Hashable] | None = None,
    ):
        """Initialize a weighted undirected graph backed by an adjacency mapping.

        Parameters
        ----------
        data:
            Optional graph input accepted directly by the constructor.
            Supported formats are:

            - ``vertex -> iterable[neighbor]`` for unweighted input, which assigns
              a default weight of ``1.0`` to every edge.
            - ``vertex -> mapping[neighbor, weight]`` for weighted input.
            - ``[(u, v), (u, v, weight), ...]`` for edge-list input.

            The input is copied into the graph's internal adjacency dictionaries.
        adjacency_matrix:
            Optional square matrix whose ``(i, j)`` entry is the weight of the
            edge between ``vertex_labels[i]`` and ``vertex_labels[j]``. A nonzero
            diagonal is rejected.
        laplacian_matrix:
            Optional square graph Laplacian. Off-diagonal entries must be
            non-positive, the matrix must be symmetric, and each diagonal must
            equal the weighted degree of the corresponding vertex.
        edge_list:
            Optional iterable of edges in either ``(u, v)`` or ``(u, v, weight)``
            form.
        vertex_labels:
            Optional labels used with matrix-based inputs. Defaults to
            ``range(n)`` when omitted.
        """
        self._adj: dict[Hashable, dict[Hashable, float]] = {}

        provided = [
            data is not None,
            adjacency_matrix is not None,
            laplacian_matrix is not None,
            edge_list is not None,
        ]
        if sum(provided) > 1:
            raise ValueError("Provide only one of data, adjacency_matrix, laplacian_matrix, or edge_list.")

        if data is not None:
            self._load_data(data)
            return

        if adjacency_matrix is not None:
            self._load_adjacency_matrix(adjacency_matrix, vertex_labels=vertex_labels)
            return

        if laplacian_matrix is not None:
            self._load_laplacian_matrix(laplacian_matrix, vertex_labels=vertex_labels)
            return

        if edge_list is not None:
            self._load_edge_list(edge_list)

    def _load_data(
        self,
        data: (
            Mapping[Hashable, Mapping[Hashable, float] | Iterable[Hashable]]
            | Iterable[Sequence[Hashable | float]]
        ),
    ) -> None:
        if isinstance(data, Mapping):
            self._load_adjacency(data)
            return

        self._load_edge_list(data)

    def _load_adjacency(
        self,
        adjacency: Mapping[Hashable, Mapping[Hashable, float] | Iterable[Hashable]],
    ) -> None:
        for vertex, neighbors in adjacency.items():
            self._adj.setdefault(vertex, {})

            if isinstance(neighbors, Mapping):
                items = neighbors.items()
            else:
                items = ((neighbor, 1.0) for neighbor in neighbors)

            for neighbor, weight in items:
                self.add_edge(vertex, neighbor, weight)

    def _load_adjacency_matrix(
        self,
        matrix: Sequence[Sequence[float]],
        *,
        vertex_labels: Sequence[Hashable] | None,
    ) -> None:
        normalized, labels = self._normalize_matrix(matrix, vertex_labels=vertex_labels)

        for vertex in labels:
            self.add_vertex(vertex)

        for i, row in enumerate(normalized):
            if row[i] != 0:
                raise ValueError("Adjacency matrix must have a zero diagonal for simple graphs.")

            for j in range(i + 1, len(row)):
                if row[j] != normalized[j][i]:
                    raise ValueError("Adjacency matrix must be symmetric for an undirected graph.")
                if row[j] != 0:
                    self.add_edge(labels[i], labels[j], row[j])

    def _load_laplacian_matrix(
        self,
        matrix: Sequence[Sequence[float]],
        *,
        vertex_labels: Sequence[Hashable] | None,
    ) -> None:
        normalized, labels = self._normalize_matrix(matrix, vertex_labels=vertex_labels)

        for vertex in labels:
            self.add_vertex(vertex)

        for i, row in enumerate(normalized):
            degree = 0.0
            for j, value in enumerate(row):
                if i == j:
                    continue
                if value != normalized[j][i]:
                    raise ValueError("Laplacian matrix must be symmetric for an undirected graph.")
                if value > 0:
                    raise ValueError("Laplacian off-diagonal entries must be non-positive.")
                degree += -value

            if row[i] != degree:
                raise ValueError("Each Laplacian diagonal entry must equal the weighted degree.")

        for i, row in enumerate(normalized):
            for j in range(i + 1, len(row)):
                weight = -row[j]
                if weight != 0:
                    self.add_edge(labels[i], labels[j], weight)

    def _load_edge_list(self, edge_list: Iterable[Sequence[Hashable | float]]) -> None:
        for edge in edge_list:
            if len(edge) == 2:
                u, v = edge
                weight = 1.0
            elif len(edge) == 3:
                u, v, weight = edge
            else:
                raise ValueError("Each edge must be (u, v) or (u, v, weight).")

            self.add_edge(u, v, weight)

    @staticmethod
    def _normalize_matrix(
        matrix: Sequence[Sequence[float]],
        *,
        vertex_labels: Sequence[Hashable] | None,
    ) -> tuple[list[list[float]], list[Hashable]]:
        normalized = [list(row) for row in matrix]
        size = len(normalized)

        if any(len(row) != size for row in normalized):
            raise ValueError("Matrix input must be square.")

        if vertex_labels is None:
            labels = list(range(size))
        else:
            labels = list(vertex_labels)
            if len(labels) != size:
                raise ValueError("vertex_labels must have the same length as the matrix dimension.")

        return normalized, labels

    def add_vertex(self, vertex: Hashable) -> None:
        """Add a vertex if it does not already exist."""
        self._adj.setdefault(vertex, {})

    def add_vertices(self, vertices: Iterable[Hashable]) -> None:
        """Add each vertex in ``vertices`` if it does not already exist."""
        for vertex in vertices:
            self.add_vertex(vertex)

    def add_edge(self, u: Hashable, v: Hashable, weight: float = 1.0) -> None:
        """Add an undirected weighted edge between ``u`` and ``v``."""
        self._adj.setdefault(u, {})
        self._adj.setdefault(v, {})
        self._adj[u][v] = weight
        self._adj[v][u] = weight

    def vertices(self) -> set[Hashable]:
        """Return the set of vertices in the graph."""
        return set(self._adj)

    def edges(self, weight: bool = False) -> set[tuple[Hashable, Hashable] | tuple[Hashable, Hashable, float]]:
        """Return the set of undirected edges in the graph."""
        edges: set[tuple[Hashable, Hashable] | tuple[Hashable, Hashable, float]] = set()
        seen: set[frozenset[Hashable]] = set()

        for u, neighbors in self._adj.items():
            for v, edge_weight in neighbors.items():
                key = frozenset((u, v))
                if key in seen:
                    continue

                seen.add(key)
                if weight:
                    edges.add((u, v, edge_weight))
                else:
                    edges.add((u, v))

        return edges

    def add_edges(self, edges: Iterable[Sequence[Hashable | float]]) -> None:
        """Add each edge from ``edges`` in ``(u, v)`` or ``(u, v, weight)`` form."""
        self._load_edge_list(edges)

    def delete_vertex(self, vertex: Hashable) -> None:
        """Delete ``vertex`` and every incident edge if it exists."""
        if vertex not in self._adj:
            return

        for neighbor in list(self._adj[vertex]):
            self._adj[neighbor].pop(vertex, None)

        del self._adj[vertex]

    def delete_edge(self, u: Hashable, v: Hashable) -> None:
        """Delete the undirected edge between ``u`` and ``v`` if it exists."""
        if u in self._adj:
            self._adj[u].pop(v, None)

        if v in self._adj:
            self._adj[v].pop(u, None)

    @classmethod
    def from_adjacency_matrix(
        cls,
        matrix: Sequence[Sequence[float]],
        *,
        vertex_labels: Sequence[Hashable] | None = None,
    ) -> Graph:
        """Build a ``Graph`` from an adjacency matrix."""
        return cls(adjacency_matrix=matrix, vertex_labels=vertex_labels)

    @classmethod
    def from_laplacian_matrix(
        cls,
        matrix: Sequence[Sequence[float]],
        *,
        vertex_labels: Sequence[Hashable] | None = None,
    ) -> Graph:
        """Build a ``Graph`` from a Laplacian matrix."""
        return cls(laplacian_matrix=matrix, vertex_labels=vertex_labels)

    @classmethod
    def from_networkx(cls, graph) -> Graph:
        """Build a ``Graph`` from a NetworkX graph.

        Parameters
        ----------
        graph:
            A NetworkX graph instance. Directed and multigraph inputs are
            rejected because this class models simple undirected graphs.
        """
        if graph.is_directed():
            raise ValueError("Graph.from_networkx() only supports undirected graphs.")

        if graph.is_multigraph():
            raise ValueError("Graph.from_networkx() does not support multigraphs.")

        adjacency: dict[Hashable, dict[Hashable, float]] = {vertex: {} for vertex in graph.nodes}

        for u, v, data in graph.edges(data=True):
            weight = data.get("weight", 1.0)
            adjacency.setdefault(u, {})[v] = weight
            adjacency.setdefault(v, {})[u] = weight

        return cls(adjacency)

    def to_networkx(self):
        """Export the graph as a NetworkX ``Graph``."""
        import networkx as nx

        graph = nx.Graph()
        graph.add_nodes_from(self._adj)

        for vertex, neighbors in self._adj.items():
            for neighbor, weight in neighbors.items():
                graph.add_edge(vertex, neighbor, weight=weight)

        return graph
