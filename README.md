# Graph

`Graph` 是一個以無向圖為核心的 Python 類別，現在重點放在乾淨的圖結構表示與常見輸入格式的轉換。
目前功能還在擴充中，但已經可以用來建立、修改、查詢圖，並和 NetworkX 互轉。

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

## NetworkX interoperability

### `to_networkx()`

把目前的 `Graph` 轉成 `networkx.Graph`。

```python
nx_g = g.to_networkx()
```

## Notes

- 這個 `Graph` 目前以無向加權圖為主。
- 未加權輸入會自動視為權重 `1.0`。
- 建構子一次只能使用一種輸入格式；不能同時傳 `data`、`edge_list`、`adjacency_matrix` 或 `laplacian_matrix`。
