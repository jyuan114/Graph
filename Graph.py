from __future__ import annotations

from collections import deque
from collections.abc import Mapping, Iterable, Hashable, Sequence
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class QuadraticSegment:
    start: float
    end: float
    a: float
    b: float
    c: float

    def value_at(self, t: float) -> float:
        """Evaluate the quadratic segment at ``t``."""
        return self.a * t**2 + self.b * t + self.c


@dataclass(frozen=True)
class EdgeSquaredDistanceProfile:
    u: Hashable
    v: Hashable
    segments: tuple[QuadraticSegment, ...]

    def value_at(self, t: float) -> float:
        """Evaluate the edge profile at position ``t`` measured from ``u``."""
        if not 0.0 <= t <= 1.0:
            raise ValueError("Edge position must lie in [0, 1].")

        for segment in self.segments:
            if segment.start <= t <= segment.end:
                return segment.value_at(t)

        # Floating-point breakpoints can leave ``t`` microscopically outside
        # a segment bound. Fall back to the nearest endpoint segment.
        if np.isclose(t, 0.0):
            return self.segments[0].value_at(0.0)
        if np.isclose(t, 1.0):
            return self.segments[-1].value_at(1.0)

        raise ValueError("No segment covers the requested edge position.")


@dataclass(frozen=True)
class EdgeSquaredDistanceMinimum:
    u: Hashable
    v: Hashable
    t: float
    value: float


@dataclass(frozen=True)
class GraphPoint:
    kind: str
    vertex: Hashable | None = None
    u: Hashable | None = None
    v: Hashable | None = None
    t: float | None = None


@dataclass(frozen=True)
class GraphSquaredDistanceMinimum:
    points: tuple[GraphPoint, ...]
    value: float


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
        self._shortest_path_distance_matrix_cache: np.ndarray | None = None
        self._laplacian_spectrum_cache: tuple[np.ndarray, np.ndarray] | None = None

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
        laplacian = np.asarray(normalized, dtype=float)

        for vertex in labels:
            self.add_vertex(vertex)

        if not np.array_equal(laplacian, laplacian.T):
            raise ValueError("Laplacian matrix must be symmetric for an undirected graph.")

        off_diagonal = laplacian.copy()
        np.fill_diagonal(off_diagonal, 0.0)

        if np.any(off_diagonal > 0):
            raise ValueError("Laplacian off-diagonal entries must be non-positive.")

        diagonal = np.diag(laplacian)
        weighted_degree = -off_diagonal.sum(axis=1)
        if not np.allclose(diagonal, weighted_degree, rtol=1e-9, atol=1e-12):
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
        self._invalidate_caches()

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
        self._invalidate_caches()

    def add_edges(self, edges: Iterable[Sequence[Hashable | float]]) -> None:
        """Add each edge from ``edges`` in ``(u, v)`` or ``(u, v, weight)`` form."""
        self._load_edge_list(edges)
        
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


    def delete_vertex(self, vertex: Hashable) -> None:
        """Delete ``vertex`` and every incident edge if it exists."""
        if vertex not in self._adj:
            return

        for neighbor in list(self._adj[vertex]):
            self._adj[neighbor].pop(vertex, None)

        del self._adj[vertex]
        self._invalidate_caches()

    def delete_edge(self, u: Hashable, v: Hashable) -> None:
        """Delete the undirected edge between ``u`` and ``v`` if it exists."""
        if u in self._adj:
            self._adj[u].pop(v, None)

        if v in self._adj:
            self._adj[v].pop(u, None)

        self._invalidate_caches()

    def _invalidate_caches(self) -> None:
        self._shortest_path_distance_matrix_cache = None
        self._laplacian_spectrum_cache = None

    def _matrix_vertex_order(self) -> list[Hashable]:
        vertices = list(self._adj)

        if all(isinstance(vertex, int) for vertex in vertices):
            expected = list(range(len(vertices)))
            if set(vertices) == set(expected):
                return expected

        return vertices

    @staticmethod
    def _vertex_sort_key(vertex: Hashable) -> tuple[str, str]:
        return (type(vertex).__name__, repr(vertex))

    def _canonical_edge_endpoints(self, u: Hashable, v: Hashable) -> tuple[Hashable, Hashable]:
        if self._vertex_sort_key(v) < self._vertex_sort_key(u):
            return v, u
        return u, v

    def adjacency_matrix(self) -> np.ndarray:
        """Return the adjacency matrix as a NumPy array."""
        vertices = self._matrix_vertex_order()
        index = {vertex: i for i, vertex in enumerate(vertices)}
        matrix = np.zeros((len(vertices), len(vertices)), dtype=float)

        for u, neighbors in self._adj.items():
            for v, weight in neighbors.items():
                matrix[index[u], index[v]] = weight

        return matrix

    def laplacian_matrix(self) -> np.ndarray:
        """Return the graph Laplacian as a NumPy array."""
        adjacency = self.adjacency_matrix()
        degrees = adjacency.sum(axis=1)
        return np.diag(degrees) - adjacency

    @staticmethod
    def _normalize_eigenvector_signs(eigenvectors: np.ndarray) -> np.ndarray:
        normalized = np.array(eigenvectors, dtype=float, copy=True)

        for column_index in range(normalized.shape[1]):
            column = normalized[:, column_index]
            pivot = int(np.argmax(np.abs(column)))
            if column[pivot] < 0:
                normalized[:, column_index] *= -1.0

        return normalized

    def laplacian_spectrum(self) -> tuple[np.ndarray, np.ndarray]:
        """Return cached Laplacian eigenvalues and sign-normalized eigenvectors."""
        if self._laplacian_spectrum_cache is None:
            laplacian = self.laplacian_matrix()
            eigenvalues, eigenvectors = np.linalg.eigh(laplacian)
            self._laplacian_spectrum_cache = (
                np.array(eigenvalues, dtype=float, copy=True),
                self._normalize_eigenvector_signs(eigenvectors),
            )

        eigenvalues, eigenvectors = self._laplacian_spectrum_cache
        return eigenvalues.copy(), eigenvectors.copy()

    def spectral_layout(self) -> dict[Hashable, tuple[float, float]]:
        """Return 2D spectral-embedding coordinates from the Laplacian eigenvectors.

        The x- and y-coordinates are taken from the second and third smallest
        Laplacian eigenvectors respectively. For graphs with fewer than three
        vertices, missing coordinates are filled with ``0.0``.
        """
        vertices = self._matrix_vertex_order()
        if not vertices:
            return {}

        _, eigenvectors = self.laplacian_spectrum()

        def normalized_column(column_index: int) -> np.ndarray:
            if column_index >= eigenvectors.shape[1]:
                return np.zeros(len(vertices), dtype=float)

            return np.array(eigenvectors[:, column_index], dtype=float, copy=True)

        x_coordinates = normalized_column(1)
        y_coordinates = normalized_column(2)

        return {
            vertex: (float(x_coordinate), float(y_coordinate))
            for vertex, x_coordinate, y_coordinate in zip(vertices, x_coordinates, y_coordinates)
        }

    def show(
        self,
        *,
        positions: Mapping[Hashable, Sequence[float]] | None = None,
        with_labels: bool = True,
        vertex_size: float = 300.0,
        vertex_color: str = "white",
        edge_color: str = "black",
        linewidth: float = 1.5,
        font_size: float = 12.0,
        ax=None,
    ):
        """Render the graph with Matplotlib using spectral coordinates by default."""
        try:
            import matplotlib.pyplot as plt
        except ImportError as exc:
            raise ImportError("Graph.show() requires matplotlib.") from exc

        vertices = self._matrix_vertex_order()
        layout = self.spectral_layout() if positions is None else dict(positions)
        missing = [vertex for vertex in vertices if vertex not in layout]
        if missing:
            raise ValueError(f"Missing coordinates for vertices: {missing!r}")

        created_axes = ax is None
        if created_axes:
            _, ax = plt.subplots()

        for u, v in self.edges():
            x0, y0 = layout[u]
            x1, y1 = layout[v]
            ax.plot([x0, x1], [y0, y1], color=edge_color, linewidth=linewidth, zorder=1)

        if vertices:
            x_coordinates = [float(layout[vertex][0]) for vertex in vertices]
            y_coordinates = [float(layout[vertex][1]) for vertex in vertices]
            ax.scatter(
                x_coordinates,
                y_coordinates,
                s=vertex_size,
                c=vertex_color,
                edgecolors=edge_color,
                zorder=2,
            )

            if with_labels:
                for vertex in vertices:
                    x_coordinate, y_coordinate = layout[vertex]
                    ax.text(
                        float(x_coordinate),
                        float(y_coordinate),
                        str(vertex),
                        ha="center",
                        va="center",
                        fontsize=font_size,
                        zorder=3,
                    )

        ax.set_aspect("equal")
        ax.axis("off")

        if created_axes:
            plt.show()

        return ax

    def __str__(self) -> str:
        """Return a compact textual summary of the graph."""
        return f"Graph(vertices={len(self.vertices())}, edges={len(self.edges())})"

    def shortest_path_distance_matrix(self) -> np.ndarray:
        """Return the unit-edge shortest-path distance matrix as a NumPy array."""
        if self._shortest_path_distance_matrix_cache is not None:
            return self._shortest_path_distance_matrix_cache.copy()

        vertices = self._matrix_vertex_order()
        index = {vertex: i for i, vertex in enumerate(vertices)}
        size = len(vertices)
        matrix = np.full((size, size), np.inf, dtype=float)

        for source in vertices:
            source_index = index[source]
            matrix[source_index, source_index] = 0.0
            queue: deque[Hashable] = deque([source])

            while queue:
                vertex = queue.popleft()
                vertex_index = index[vertex]
                next_distance = matrix[source_index, vertex_index] + 1.0

                for neighbor in self._adj[vertex]:
                    neighbor_index = index[neighbor]
                    if matrix[source_index, neighbor_index] != np.inf:
                        continue

                    matrix[source_index, neighbor_index] = next_distance
                    queue.append(neighbor)

        self._shortest_path_distance_matrix_cache = matrix
        return matrix.copy()

    def sum_squared_distances_at_vertex(self, vertex: Hashable) -> float:
        """Return the sum of squared unit-edge distances from ``vertex`` to all vertices."""
        vertices = self._matrix_vertex_order()
        if vertex not in self._adj:
            raise KeyError(vertex)

        row_index = vertices.index(vertex)
        distances = self.shortest_path_distance_matrix()[row_index]
        return float(np.sum(distances**2))

    def sum_squared_distance_profile_on_edge(self, u: Hashable, v: Hashable) -> EdgeSquaredDistanceProfile:
        """Return the piecewise quadratic squared-distance profile along edge ``(u, v)``."""
        if u not in self._adj:
            raise KeyError(u)
        if v not in self._adj:
            raise KeyError(v)
        if v not in self._adj[u]:
            raise ValueError("Vertices must be adjacent.")

        vertices = self._matrix_vertex_order()
        index = {vertex: i for i, vertex in enumerate(vertices)}
        distances = self.shortest_path_distance_matrix()
        u_distances = distances[index[u]]
        v_distances = distances[index[v]]

        if np.isinf(u_distances).any() or np.isinf(v_distances).any():
            return EdgeSquaredDistanceProfile(
                u=u,
                v=v,
                segments=(QuadraticSegment(0.0, 1.0, 0.0, 0.0, float(np.inf)),),
            )

        switches = (1.0 + v_distances - u_distances) / 2.0
        inner_switches = switches[(0.0 < switches) & (switches < 1.0)]
        ordered = np.unique(np.concatenate(([0.0], inner_switches, [1.0])))

        segments: list[QuadraticSegment] = []

        for start, end in zip(ordered, ordered[1:]):
            midpoint = (start + end) / 2.0
            a = 0.0
            b = 0.0
            c = 0.0

            for du, dv in zip(u_distances, v_distances):
                via_u = midpoint + du <= (1.0 - midpoint) + dv
                if via_u:
                    a += 1.0
                    b += 2.0 * du
                    c += du**2
                else:
                    offset = 1.0 + dv
                    a += 1.0
                    b -= 2.0 * offset
                    c += offset**2

            segments.append(QuadraticSegment(start=start, end=end, a=a, b=b, c=c))

        return EdgeSquaredDistanceProfile(u=u, v=v, segments=tuple(segments))

    def min_sum_squared_distance_on_edge(self, u: Hashable, v: Hashable) -> EdgeSquaredDistanceMinimum:
        """Return the minimizing position and value of the squared-distance profile on edge ``(u, v)``."""
        profile = self.sum_squared_distance_profile_on_edge(u, v)
        best_t = 0.0
        best_value = float(np.inf)

        for segment in profile.segments:
            candidates = [segment.start, segment.end]
            if segment.a != 0:
                critical_t = -segment.b / (2.0 * segment.a)
                if segment.start <= critical_t <= segment.end:
                    candidates.append(float(critical_t))

            for candidate_t in candidates:
                candidate_value = segment.value_at(candidate_t)
                if candidate_value < best_value:
                    best_t = candidate_t
                    best_value = candidate_value

        return EdgeSquaredDistanceMinimum(u=u, v=v, t=best_t, value=best_value)

    def min_sum_squared_distance(self) -> GraphSquaredDistanceMinimum:
        """Return all graph positions achieving the minimum squared-distance sum."""
        vertices = self._matrix_vertex_order()
        if not vertices:
            raise ValueError("Graph must be non-empty.")

        distances = self.shortest_path_distance_matrix()
        if np.isinf(distances).any():
            raise ValueError("Graph must be connected.")

        tolerance = 1e-12
        best_value = float(np.inf)
        best_points: list[GraphPoint] = []

        def register(point: GraphPoint, value: float) -> None:
            nonlocal best_value, best_points

            if value + tolerance < best_value:
                best_value = value
                best_points = [point]
                return

            if np.isclose(value, best_value, atol=tolerance, rtol=0.0) and point not in best_points:
                best_points.append(point)

        # vectorize 
        vertex_values = np.sum(distances**2, axis=1)

        for vertex, value in zip(vertices, vertex_values):
            register(GraphPoint(kind="vertex", vertex=vertex), float(value))

        for edge in self.edges():
            u, v = self._canonical_edge_endpoints(*edge)
            edge_minimum = self.min_sum_squared_distance_on_edge(u, v)

            if np.isclose(edge_minimum.t, 0.0, atol=tolerance, rtol=0.0):
                point = GraphPoint(kind="vertex", vertex=u)
            elif np.isclose(edge_minimum.t, 1.0, atol=tolerance, rtol=0.0):
                point = GraphPoint(kind="vertex", vertex=v)
            else:
                point = GraphPoint(kind="edge", u=u, v=v, t=edge_minimum.t)

            register(point, edge_minimum.value)

        best_points.sort(
            key=lambda point: (
                point.kind,
                self._vertex_sort_key(point.vertex) if point.vertex is not None else ("", ""),
                self._vertex_sort_key(point.u) if point.u is not None else ("", ""),
                self._vertex_sort_key(point.v) if point.v is not None else ("", ""),
                point.t if point.t is not None else -1.0,
            )
        )
        return GraphSquaredDistanceMinimum(points=tuple(best_points), value=best_value)

    AM = adjacency_matrix
    LM = laplacian_matrix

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
