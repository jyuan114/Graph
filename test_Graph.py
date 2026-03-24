import unittest

import numpy as np

from Graph import Graph


class TestGraph(unittest.TestCase):
    def test_init_from_unweighted_adjacency_assigns_default_weight(self):
        graph = Graph({"A": ["B"], "B": ["C"]})

        self.assertEqual(graph._adj["A"]["B"], 1.0)
        self.assertEqual(graph._adj["B"]["A"], 1.0)
        self.assertEqual(graph._adj["B"]["C"], 1.0)
        self.assertEqual(graph._adj["C"]["B"], 1.0)

    def test_init_from_weighted_adjacency_preserves_weights(self):
        graph = Graph({"A": {"B": 2.5}, "B": {"C": 3.0}})

        self.assertEqual(graph._adj["A"]["B"], 2.5)
        self.assertEqual(graph._adj["B"]["A"], 2.5)
        self.assertEqual(graph._adj["B"]["C"], 3.0)
        self.assertEqual(graph._adj["C"]["B"], 3.0)

    def test_init_from_edge_list_supports_weighted_and_unweighted_edges(self):
        graph = Graph([("A", "B"), ("B", "C", 2.5)])

        self.assertEqual(graph._adj["A"]["B"], 1.0)
        self.assertEqual(graph._adj["B"]["A"], 1.0)
        self.assertEqual(graph._adj["B"]["C"], 2.5)
        self.assertEqual(graph._adj["C"]["B"], 2.5)

    def test_from_adjacency_matrix_uses_vertex_labels(self):
        graph = Graph.from_adjacency_matrix(
            [
                [0, 2.0, 0],
                [2.0, 0, 1.5],
                [0, 1.5, 0],
            ],
            vertex_labels=["A", "B", "C"],
        )

        self.assertEqual(graph._adj["A"]["B"], 2.0)
        self.assertEqual(graph._adj["B"]["A"], 2.0)
        self.assertEqual(graph._adj["B"]["C"], 1.5)
        self.assertEqual(graph._adj["C"]["B"], 1.5)

    def test_from_adjacency_matrix_accepts_numpy_array(self):
        graph = Graph.from_adjacency_matrix(
            np.array(
                [
                    [0.0, 2.0, 0.0],
                    [2.0, 0.0, 1.5],
                    [0.0, 1.5, 0.0],
                ]
            ),
            vertex_labels=["A", "B", "C"],
        )

        self.assertEqual(graph._adj["A"]["B"], 2.0)
        self.assertEqual(graph._adj["B"]["A"], 2.0)
        self.assertEqual(graph._adj["B"]["C"], 1.5)
        self.assertEqual(graph._adj["C"]["B"], 1.5)

    def test_from_laplacian_matrix_recovers_weights(self):
        graph = Graph.from_laplacian_matrix(
            [
                [2.0, -2.0, 0],
                [-2.0, 3.5, -1.5],
                [0, -1.5, 1.5],
            ],
            vertex_labels=["A", "B", "C"],
        )

        self.assertEqual(graph._adj["A"]["B"], 2.0)
        self.assertEqual(graph._adj["B"]["A"], 2.0)
        self.assertEqual(graph._adj["B"]["C"], 1.5)
        self.assertEqual(graph._adj["C"]["B"], 1.5)

    def test_from_laplacian_matrix_accepts_numpy_array(self):
        graph = Graph.from_laplacian_matrix(
            np.array(
                [
                    [2.0, -2.0, 0.0],
                    [-2.0, 3.5, -1.5],
                    [0.0, -1.5, 1.5],
                ]
            ),
            vertex_labels=["A", "B", "C"],
        )

        self.assertEqual(graph._adj["A"]["B"], 2.0)
        self.assertEqual(graph._adj["B"]["A"], 2.0)
        self.assertEqual(graph._adj["B"]["C"], 1.5)
        self.assertEqual(graph._adj["C"]["B"], 1.5)

    def test_init_rejects_multiple_input_representations(self):
        with self.assertRaises(ValueError):
            Graph({"A": ["B"]}, edge_list=[("A", "B")])

    def test_init_rejects_invalid_laplacian_matrix(self):
        with self.assertRaises(ValueError):
            Graph.from_laplacian_matrix(
                [
                    [1.0, -2.0],
                    [-2.0, 1.0],
                ]
            )

    def test_add_vertex_creates_empty_neighbor_mapping(self):
        graph = Graph()
        graph.add_vertex("solo")

        self.assertIn("solo", graph._adj)
        self.assertEqual(graph._adj["solo"], {})

    def test_add_vertices_creates_each_vertex(self):
        graph = Graph()
        graph.add_vertices(["A", "B", "C"])

        self.assertCountEqual(graph._adj, ["A", "B", "C"])
        self.assertEqual(graph._adj["A"], {})
        self.assertEqual(graph._adj["B"], {})
        self.assertEqual(graph._adj["C"], {})

    def test_add_edge_is_undirected(self):
        graph = Graph()
        graph.add_edge("A", "B", 4.0)

        self.assertEqual(graph._adj["A"]["B"], 4.0)
        self.assertEqual(graph._adj["B"]["A"], 4.0)

    def test_vertices_returns_vertex_set(self):
        graph = Graph({"A": {"B": 2.0}, "C": []})

        self.assertEqual(graph.vertices(), {"A", "B", "C"})

    def test_edges_returns_undirected_edge_set_without_weight_by_default(self):
        graph = Graph({"A": {"B": 2.0}, "B": {"C": 3.5}, "D": []})

        self.assertEqual(graph.edges(), {("A", "B"), ("B", "C")})

    def test_edges_returns_weighted_edge_set_when_requested(self):
        graph = Graph({"A": {"B": 2.0}, "B": {"C": 3.5}, "D": []})

        self.assertEqual(graph.edges(weight=True), {("A", "B", 2.0), ("B", "C", 3.5)})

    def test_add_edges_supports_weighted_and_unweighted_edges(self):
        graph = Graph()
        graph.add_edges([("A", "B"), ("B", "C", 2.5)])

        self.assertEqual(graph._adj["A"]["B"], 1.0)
        self.assertEqual(graph._adj["B"]["A"], 1.0)
        self.assertEqual(graph._adj["B"]["C"], 2.5)
        self.assertEqual(graph._adj["C"]["B"], 2.5)

    def test_add_edges_rejects_invalid_edge_shape(self):
        graph = Graph()

        with self.assertRaises(ValueError):
            graph.add_edges([("A",)])

    def test_delete_edge_removes_both_directions(self):
        graph = Graph({"A": {"B": 4.0}, "B": {"C": 2.0}})

        graph.delete_edge("A", "B")

        self.assertNotIn("B", graph._adj["A"])
        self.assertNotIn("A", graph._adj["B"])
        self.assertEqual(graph._adj["B"]["C"], 2.0)
        self.assertEqual(graph._adj["C"]["B"], 2.0)

    def test_delete_edge_ignores_missing_edge(self):
        graph = Graph({"A": {"B": 1.0}})

        graph.delete_edge("A", "C")

        self.assertEqual(graph._adj["A"]["B"], 1.0)
        self.assertEqual(graph._adj["B"]["A"], 1.0)

    def test_delete_vertex_removes_vertex_and_incident_edges(self):
        graph = Graph({"A": {"B": 1.0}, "B": {"C": 2.0}, "D": []})

        graph.delete_vertex("B")

        self.assertNotIn("B", graph._adj)
        self.assertNotIn("B", graph._adj["A"])
        self.assertNotIn("B", graph._adj["C"])
        self.assertEqual(graph._adj["D"], {})

    def test_delete_vertex_ignores_missing_vertex(self):
        graph = Graph({"A": {"B": 1.0}})

        graph.delete_vertex("Z")

        self.assertIn("A", graph._adj)
        self.assertEqual(graph._adj["A"]["B"], 1.0)
        self.assertEqual(graph._adj["B"]["A"], 1.0)

    def test_from_networkx_rejects_directed_graphs(self):
        import networkx as nx

        nx_graph = nx.DiGraph()
        nx_graph.add_edge("A", "B")

        with self.assertRaises(ValueError):
            Graph.from_networkx(nx_graph)

    def test_from_networkx_rejects_multigraphs(self):
        import networkx as nx

        nx_graph = nx.MultiGraph()
        nx_graph.add_edge("A", "B")

        with self.assertRaises(ValueError):
            Graph.from_networkx(nx_graph)

    def test_from_networkx_uses_default_weight_when_missing(self):
        import networkx as nx

        nx_graph = nx.Graph()
        nx_graph.add_edge("A", "B")

        graph = Graph.from_networkx(nx_graph)

        self.assertEqual(graph._adj["A"]["B"], 1.0)
        self.assertEqual(graph._adj["B"]["A"], 1.0)

    def test_to_networkx_round_trips_nodes_and_weights(self):
        graph = Graph({"A": {"B": 2.0}, "C": []})

        nx_graph = graph.to_networkx()

        self.assertCountEqual(nx_graph.nodes, ["A", "B", "C"])
        self.assertEqual(nx_graph["A"]["B"]["weight"], 2.0)


if __name__ == "__main__":
    unittest.main()
