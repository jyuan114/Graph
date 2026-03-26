# Graph

`Graph` 是一個以無向圖為核心的 Python 類別，現在重點放在乾淨的圖結構表示與常見輸入格式的轉換。
目前功能還在擴充中，但已經可以用來建立、修改、查詢圖，並和 NetworkX 互轉。

## Notes

- 這個 `Graph` 目前以無向加權圖為主。
- 未加權輸入會自動視為權重 `1.0`。
- 建構子一次只能使用一種輸入格式；不能同時傳 `data`、`edge_list`、`adjacency_matrix` 或 `laplacian_matrix`。

## Overview

```python
from Graph import Graph
```

`Graph` 以 adjacency mapping 儲存資料，邊預設為無向且可帶權重。

## Creating a graph

### From adjacency data

未加權鄰接資料會自動把每條邊的權重設成 `1.0`。

```python
g = Graph({
    "A": ["B", "C"],
    "B": ["C"],
})
```

加權鄰接資料則會保留你提供的權重。

```python
g = Graph({
    "A": {"B": 2.0, "C": 3.5},
    "B": {"C": 1.5},
})
```

### From edge list

edge list 支援 `(u, v)` 和 `(u, v, weight)` 兩種格式。

```python
g = Graph([
    ("A", "B"),
    ("B", "C", 2.5),
])
```

### From adjacency matrix

使用 `from_adjacency_matrix` 可以從鄰接矩陣建立圖。矩陣必須是方陣、對稱，且對角線必須為 `0`。

```python
g = Graph.from_adjacency_matrix(
    [
        [0, 2.0, 0],
        [2.0, 0, 1.5],
        [0, 1.5, 0],
    ],
    vertex_labels=["A", "B", "C"],
)
```

若不提供 `vertex_labels`，頂點名稱會預設為 `0, 1, 2, ...`。

### From Laplacian matrix

使用 `from_laplacian_matrix` 可以從 Laplacian matrix 還原圖。矩陣必須符合無向圖 Laplacian 的基本條件。

```python
g = Graph.from_laplacian_matrix(
    [
        [2.0, -2.0, 0],
        [-2.0, 3.5, -1.5],
        [0, -1.5, 1.5],
    ],
    vertex_labels=["A", "B", "C"],
)
```

### From NetworkX

可以直接把 `networkx.Graph` 轉成這個專案的 `Graph`。不支援 directed graph 和 multigraph。

```python
import networkx as nx

nx_g = nx.Graph()
nx_g.add_edge("A", "B", weight=2.0)

g = Graph.from_networkx(nx_g)
```

## Basic operations

### `add_vertex(vertex)`

加入單一頂點。如果頂點已存在，不會報錯。

```python
g.add_vertex("D")
```

### `add_vertices(vertices)`

一次加入多個頂點。

```python
g.add_vertices(["D", "E", "F"])
```

### `add_edge(u, v, weight=1.0)`

加入一條無向邊。若端點不存在，會自動建立；未提供權重時預設為 `1.0`。

```python
g.add_edge("A", "D")
g.add_edge("A", "E", 4.0)
```

### `add_edges(edges)`

一次加入多條邊，格式和初始化 edge list 相同。

```python
g.add_edges([
    ("A", "B"),
    ("B", "C", 2.5),
])
```

### `delete_edge(u, v)`

刪除一條無向邊。若邊不存在，會直接略過。

```python
g.delete_edge("A", "B")
```

### `delete_vertex(vertex)`

刪除頂點，以及所有和它相連的邊。若頂點不存在，會直接略過。

```python
g.delete_vertex("B")
```

## Querying the graph

### `vertices()`

回傳目前所有頂點的 `set`。

```python
g.vertices()
# {"A", "B", "C"}
```

### `edges(weight=False)`

回傳目前所有無向邊的 `set`。

`weight=False` 時，回傳 `(u, v)`：

```python
g.edges()
# {("A", "B"), ("B", "C")}
```

`weight=True` 時，回傳 `(u, v, weight)`：

```python
g.edges(weight=True)
# {("A", "B", 2.0), ("B", "C", 1.5)}
```

### `adjacency_matrix()`

Return the graph adjacency matrix as a `numpy.ndarray`.
This is an analytical view of the graph rather than the primary storage format.

```python
g = Graph({
    "A": {"B": 2.0},
    "B": {"C": 1.5},
})

g.adjacency_matrix()
# array([
#     [0. , 2. , 0. ],
#     [2. , 0. , 1.5],
#     [0. , 1.5, 0. ],
# ])
```

Vertex order follows these rules:

- if all vertex labels are integers and exactly match `0, 1, ..., n-1`, that numeric order is used
- otherwise the matrix follows the graph's internal dictionary insertion order

### `laplacian_matrix()`

Return the graph Laplacian matrix as a `numpy.ndarray`.

```python
g.laplacian_matrix()
# array([
#     [ 2. , -2. ,  0. ],
#     [-2. ,  3.5, -1.5],
#     [ 0. , -1.5,  1.5],
# ])
```

### `laplacian_spectrum()`

Return the Laplacian eigenvalues and eigenvectors as a pair
`(eigenvalues, eigenvectors)`.

This result is cached and invalidated automatically whenever the graph is
modified. The returned eigenvectors are sign-normalized so repeated calls use a
stable orientation.

```python
eigenvalues, eigenvectors = g.laplacian_spectrum()
```

### `spectral_layout()`

Return a dictionary of 2D coordinates produced by a Laplacian spectral embedding.

This method reads the cached Laplacian spectrum, takes the second and third
smallest eigenvectors, and uses them as the x- and y-coordinates of each vertex.

```python
g = Graph({
    "A": {"B": 1.0},
    "B": {"C": 1.0},
    "C": {"D": 1.0},
})

layout = g.spectral_layout()
# {
#     "A": (..., ...),
#     "B": (..., ...),
#     "C": (..., ...),
#     "D": (..., ...),
# }
```

This is intended as a layout helper for future visualization and research work.
For graphs with fewer than three vertices, missing coordinate directions are
filled with `0.0`.

### `show()`

Render the graph with `matplotlib`.

By default this uses `spectral_layout()` for vertex coordinates, so the drawing
follows the Laplacian-based embedding used elsewhere in the package.

```python
g.show()
```

You may also pass explicit coordinates:

```python
g.show(
    positions={
        "A": (0.0, 0.0),
        "B": (1.0, 0.0),
        "C": (0.5, 1.0),
    }
)
```

Printing the graph returns a short textual summary:

```python
print(g)
```

### `AM()` and `LM()`

Short aliases for `adjacency_matrix()` and `laplacian_matrix()`.

## NetworkX interoperability

### `to_networkx()`

把目前的 `Graph` 轉成 `networkx.Graph`。

```python
nx_g = g.to_networkx()
```


## Metric-space utilities

The graph also provides a small set of metric-space style utilities.
These methods treat every edge as having length `1` and ignore the stored edge `weight`.
Distances are therefore computed by unweighted shortest-path length.

This feature group is useful when you want to study positions on the graph itself,
including positions that may lie inside an edge rather than exactly at a vertex.

### `shortest_path_distance_matrix()`

Return the all-pairs shortest-path distance matrix as a `numpy.ndarray`.
Each edge contributes distance `1`, so this matrix is based on graph structure only.
Disconnected pairs are reported as `np.inf`.

```python
g = Graph({
    "A": {"B": 10.0},
    "B": {"C": 20.0},
})

g.shortest_path_distance_matrix()
# array([
#     [0., 1., 2.],
#     [1., 0., 1.],
#     [2., 1., 0.],
# ])
```

### `sum_squared_distances_at_vertex(vertex)`

Return the sum of squared shortest-path distances from `vertex` to every vertex in the graph.

```python
g = Graph({
    "A": {"B": 5.0},
    "B": {"C": 7.0},
})

g.sum_squared_distances_at_vertex("A")
# 0^2 + 1^2 + 2^2 = 5.0
```

If the graph is disconnected and some vertices are unreachable from `vertex`,
the result is `np.inf`.

### `sum_squared_distance_profile_on_edge(u, v)`

Return a piecewise quadratic profile for the sum of squared distances along the edge `(u, v)`.
The position parameter `t` is measured from `u` toward `v`, with `t in [0, 1]`.

The return value is an `EdgeSquaredDistanceProfile` containing one or more
`QuadraticSegment`s. On each segment, the total squared-distance function has the form:

```python
S(t) = a * t**2 + b * t + c
```

This is useful because the nearest route to a target vertex can switch between
the `u` side and the `v` side as you move along the edge, so the full function
may be piecewise quadratic rather than a single quadratic on all of `[0, 1]`.

```python
profile = g.sum_squared_distance_profile_on_edge("A", "B")
profile.segments
profile.value_at(0.25)
```

### `min_sum_squared_distance_on_edge(u, v)`

Return the minimizing position on the edge `(u, v)` together with the minimum value
of the squared-distance sum.

The return value is an `EdgeSquaredDistanceMinimum` with these fields:

- `u`, `v`: the queried edge
- `t`: the minimizing position in `[0, 1]`, measured from `u`
- `value`: the minimum of the squared-distance sum on that edge

```python
result = g.min_sum_squared_distance_on_edge("A", "B")
result.t
result.value
```

### `min_sum_squared_distance()`

Return the global minimum of the squared-distance sum on the whole graph.
This method checks every vertex and every undirected edge, then returns all
positions attaining the same minimum value.

The return value is a `GraphSquaredDistanceMinimum` with these fields:

- `points`: a tuple of minimizing `GraphPoint`s
- `value`: the shared minimum value

Each `GraphPoint` is one of:

- `GraphPoint(kind="vertex", vertex=...)` for a minimizing vertex
- `GraphPoint(kind="edge", u=..., v=..., t=...)` for a minimizing interior edge position

```python
result = g.min_sum_squared_distance()
result.points
result.value
```

This method is intended for this package's undirected `Graph` class.
The edge position `t` is always interpreted along an undirected edge between
`u` and `v`, with `t in [0, 1]`.

The graph must be connected and non-empty.
If the graph is disconnected or empty, the method raises `ValueError`.

### Maintenance notes

These five methods are designed as one coherent group:

- `shortest_path_distance_matrix()` is the shared structural cache
- `sum_squared_distances_at_vertex(vertex)` is the vertex-only scalar version
- `sum_squared_distance_profile_on_edge(u, v)` is the edge-local analytic version
- `min_sum_squared_distance_on_edge(u, v)` is a minimization wrapper built on the profile
- `min_sum_squared_distance()` is the whole-graph wrapper over all vertices and edges

If the distance model changes in the future, for example from unit-edge length to
weight-based length, update this feature group consistently as a set.
