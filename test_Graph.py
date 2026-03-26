import unittest

import numpy as np

from Graph import (
    EdgeSquaredDistanceMinimum,
    EdgeSquaredDistanceProfile,
    Graph,
    GraphPoint,
    GraphSquaredDistanceMinimum,
    QuadraticSegment,
)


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

    def test_adjacency_matrix_returns_numpy_array_in_dict_order_for_non_integer_labels(self):
        graph = Graph()
        graph.add_vertex("B")
        graph.add_vertex("A")
        graph.add_edge("B", "C", 2.5)

        matrix = graph.adjacency_matrix()

        self.assertIsInstance(matrix, np.ndarray)
        np.testing.assert_array_equal(
            matrix,
            np.array(
                [
                    [0.0, 0.0, 2.5],
                    [0.0, 0.0, 0.0],
                    [2.5, 0.0, 0.0],
                ]
            ),
        )

    def test_adjacency_matrix_uses_canonical_order_for_zero_based_integer_labels(self):
        graph = Graph()
        graph.add_edge(2, 0, 1.5)
        graph.add_edge(1, 2, 3.0)

        matrix = graph.adjacency_matrix()

        np.testing.assert_array_equal(
            matrix,
            np.array(
                [
                    [0.0, 0.0, 1.5],
                    [0.0, 0.0, 3.0],
                    [1.5, 3.0, 0.0],
                ]
            ),
        )

    def test_laplacian_matrix_returns_numpy_array(self):
        graph = Graph({"A": {"B": 2.0}, "B": {"C": 1.5}})

        matrix = graph.laplacian_matrix()

        self.assertIsInstance(matrix, np.ndarray)
        np.testing.assert_array_equal(
            matrix,
            np.array(
                [
                    [2.0, -2.0, 0.0],
                    [-2.0, 3.5, -1.5],
                    [0.0, -1.5, 1.5],
                ]
            ),
        )

    def test_shortest_path_distance_matrix_returns_unit_edge_distances(self):
        graph = Graph({"A": {"B": 2.0}, "B": {"C": 7.5}})

        matrix = graph.shortest_path_distance_matrix()

        np.testing.assert_array_equal(
            matrix,
            np.array(
                [
                    [0.0, 1.0, 2.0],
                    [1.0, 0.0, 1.0],
                    [2.0, 1.0, 0.0],
                ]
            ),
        )

    def test_shortest_path_distance_matrix_uses_canonical_order_for_zero_based_integer_labels(self):
        graph = Graph()
        graph.add_edge(2, 0, 4.0)
        graph.add_edge(1, 2, 3.0)

        matrix = graph.shortest_path_distance_matrix()

        np.testing.assert_array_equal(
            matrix,
            np.array(
                [
                    [0.0, 2.0, 1.0],
                    [2.0, 0.0, 1.0],
                    [1.0, 1.0, 0.0],
                ]
            ),
        )

    def test_shortest_path_distance_matrix_uses_infinity_for_disconnected_vertices(self):
        graph = Graph({"A": {"B": 2.0}, "C": []})

        matrix = graph.shortest_path_distance_matrix()

        np.testing.assert_array_equal(
            matrix,
            np.array(
                [
                    [0.0, 1.0, np.inf],
                    [1.0, 0.0, np.inf],
                    [np.inf, np.inf, 0.0],
                ]
            ),
        )

    def test_shortest_path_distance_matrix_recomputes_after_graph_update(self):
        graph = Graph({"A": {"B": 1.0}, "B": {"C": 1.0}})

        first = graph.shortest_path_distance_matrix()
        graph.add_edge("A", "C", 1.0)
        second = graph.shortest_path_distance_matrix()

        np.testing.assert_array_equal(
            first,
            np.array(
                [
                    [0.0, 1.0, 2.0],
                    [1.0, 0.0, 1.0],
                    [2.0, 1.0, 0.0],
                ]
            ),
        )
        np.testing.assert_array_equal(
            second,
            np.array(
                [
                    [0.0, 1.0, 1.0],
                    [1.0, 0.0, 1.0],
                    [1.0, 1.0, 0.0],
                ]
            ),
        )

    def test_sum_squared_distances_at_vertex_uses_unit_edge_distances(self):
        graph = Graph({"A": {"B": 2.0}, "B": {"C": 7.5}})

        value = graph.sum_squared_distances_at_vertex("A")

        self.assertEqual(value, 5.0)

    def test_sum_squared_distances_at_vertex_returns_zero_for_isolated_vertex(self):
        graph = Graph({"solo": []})

        value = graph.sum_squared_distances_at_vertex("solo")

        self.assertEqual(value, 0.0)

    def test_sum_squared_distances_at_vertex_returns_infinity_when_graph_is_disconnected(self):
        graph = Graph({"A": {"B": 1.0}, "C": []})

        value = graph.sum_squared_distances_at_vertex("A")

        self.assertEqual(value, np.inf)

    def test_sum_squared_distances_at_vertex_raises_for_missing_vertex(self):
        graph = Graph({"A": {"B": 1.0}})

        with self.assertRaises(KeyError):
            graph.sum_squared_distances_at_vertex("Z")

    def test_sum_squared_distance_profile_on_edge_returns_single_quadratic_for_path_edge(self):
        graph = Graph({"A": {"B": 1.0}, "B": {"C": 1.0}})

        profile = graph.sum_squared_distance_profile_on_edge("A", "B")

        self.assertIsInstance(profile, EdgeSquaredDistanceProfile)
        self.assertEqual(profile.u, "A")
        self.assertEqual(profile.v, "B")
        self.assertEqual(
            profile.segments,
            (QuadraticSegment(start=0.0, end=1.0, a=3.0, b=-6.0, c=5.0),),
        )
        self.assertEqual(profile.value_at(0.0), 5.0)
        self.assertEqual(profile.value_at(1.0), 2.0)

    def test_sum_squared_distance_profile_on_edge_returns_piecewise_quadratic_for_cycle_edge(self):
        graph = Graph({"A": {"B": 1.0, "C": 1.0}, "B": {"C": 1.0}})

        profile = graph.sum_squared_distance_profile_on_edge("A", "B")

        self.assertEqual(
            profile.segments,
            (
                QuadraticSegment(start=0.0, end=0.5, a=3.0, b=0.0, c=2.0),
                QuadraticSegment(start=0.5, end=1.0, a=3.0, b=-6.0, c=5.0),
            ),
        )
        self.assertEqual(profile.value_at(0.25), 2.1875)
        self.assertEqual(profile.value_at(0.75), 2.1875)
        self.assertEqual(profile.value_at(0.5), 2.75)

    def test_sum_squared_distance_profile_on_edge_returns_infinite_profile_when_component_is_not_global(self):
        graph = Graph({"A": {"B": 1.0}, "C": []})

        profile = graph.sum_squared_distance_profile_on_edge("A", "B")

        self.assertEqual(
            profile.segments,
            (QuadraticSegment(start=0.0, end=1.0, a=0.0, b=0.0, c=np.inf),),
        )
        self.assertEqual(profile.value_at(0.4), np.inf)

    def test_sum_squared_distance_profile_on_edge_rejects_non_edge(self):
        graph = Graph({"A": {"B": 1.0}, "B": {"C": 1.0}})

        with self.assertRaises(ValueError):
            graph.sum_squared_distance_profile_on_edge("A", "C")

    def test_sum_squared_distance_profile_on_edge_raises_for_missing_vertex(self):
        graph = Graph({"A": {"B": 1.0}})

        with self.assertRaises(KeyError):
            graph.sum_squared_distance_profile_on_edge("A", "Z")

    def test_edge_squared_distance_profile_value_at_rejects_out_of_bounds_positions(self):
        profile = EdgeSquaredDistanceProfile(
            u="A",
            v="B",
            segments=(QuadraticSegment(start=0.0, end=1.0, a=1.0, b=0.0, c=0.0),),
        )

        with self.assertRaises(ValueError):
            profile.value_at(-0.1)

    def test_min_sum_squared_distance_on_edge_returns_endpoint_minimizer_when_best_at_vertex(self):
        graph = Graph({"A": {"B": 1.0}, "B": {"C": 1.0}})

        result = graph.min_sum_squared_distance_on_edge("A", "B")

        self.assertIsInstance(result, EdgeSquaredDistanceMinimum)
        self.assertEqual(result.u, "A")
        self.assertEqual(result.v, "B")
        self.assertEqual(result.t, 1.0)
        self.assertEqual(result.value, 2.0)

    def test_min_sum_squared_distance_on_edge_returns_interior_minimizer_when_quadratic_vertex_is_inside(self):
        graph = Graph({"A": {"B": 1.0}, "C": {"A": 1.0}, "D": {"A": 1.0}, "E": {"B": 1.0}})

        result = graph.min_sum_squared_distance_on_edge("A", "B")

        self.assertEqual(result.t, 0.2)
        self.assertEqual(result.value, 6.8)

    def test_min_sum_squared_distance_on_edge_returns_infinite_value_for_disconnected_graph(self):
        graph = Graph({"A": {"B": 1.0}, "C": []})

        result = graph.min_sum_squared_distance_on_edge("A", "B")

        self.assertEqual(result.t, 0.0)
        self.assertEqual(result.value, np.inf)

    def test_min_sum_squared_distance_returns_vertex_minimizer_for_path_graph(self):
        graph = Graph({"A": {"B": 1.0}, "B": {"C": 1.0}})

        result = graph.min_sum_squared_distance()

        self.assertIsInstance(result, GraphSquaredDistanceMinimum)
        self.assertEqual(result.value, 2.0)
        self.assertEqual(result.points, (GraphPoint(kind="vertex", vertex="B"),))

    def test_min_sum_squared_distance_returns_edge_interior_minimizer_for_two_vertex_graph(self):
        graph = Graph({"A": {"B": 1.0}})

        result = graph.min_sum_squared_distance()

        self.assertEqual(result.value, 0.5)
        self.assertEqual(result.points, (GraphPoint(kind="edge", u="A", v="B", t=0.5),))

    def test_min_sum_squared_distance_returns_all_minimizing_vertices_when_tied(self):
        graph = Graph({"A": {"B": 1.0, "C": 1.0}, "B": {"C": 1.0}})

        result = graph.min_sum_squared_distance()

        self.assertEqual(result.value, 2.0)
        self.assertEqual(
            result.points,
            (
                GraphPoint(kind="vertex", vertex="A"),
                GraphPoint(kind="vertex", vertex="B"),
                GraphPoint(kind="vertex", vertex="C"),
            ),
        )

    def test_min_sum_squared_distance_rejects_empty_graph(self):
        graph = Graph()

        with self.assertRaises(ValueError):
            graph.min_sum_squared_distance()

    def test_min_sum_squared_distance_rejects_disconnected_graph(self):
        graph = Graph({"A": {"B": 1.0}, "C": []})

        with self.assertRaises(ValueError):
            graph.min_sum_squared_distance()

    def test_min_sum_squared_distance_returns_single_vertex_for_singleton_graph(self):
        graph = Graph({"solo": []})

        result = graph.min_sum_squared_distance()

        self.assertEqual(result.value, 0.0)
        self.assertEqual(result.points, (GraphPoint(kind="vertex", vertex="solo"),))

    def test_matrix_aliases_match_primary_methods(self):
        graph = Graph({"A": {"B": 2.0}, "B": {"C": 1.5}})

        np.testing.assert_array_equal(graph.AM(), graph.adjacency_matrix())
        np.testing.assert_array_equal(graph.LM(), graph.laplacian_matrix())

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
