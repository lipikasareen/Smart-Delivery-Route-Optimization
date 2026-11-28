
import unittest
import pandas as pd
import networkx as nx
import tempfile
import os

from src.graph import create_delivery_graph, find_shortest_route


class TestDeliveryGraph(unittest.TestCase):

    def setUp(self):

        # Creating sample road data
        self.test_data = pd.DataFrame({
            "source": ["A", "B", "A"],
            "destination": ["B", "C", "C"],
            "distance": [4, 3, 10]
        })

        # Creating temporary CSV file
        self.temp_file = tempfile.NamedTemporaryFile(
            suffix=".csv",
            delete=False
        )

        self.test_data.to_csv(
            self.temp_file.name,
            index=False
        )

        self.temp_file.close()

        # Creating delivery graph
        self.graph = create_delivery_graph(
            self.temp_file.name
        )

    def tearDown(self):

        # Removing temporary CSV file
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_graph_creation(self):

        # Checking graph nodes and edges
        self.assertEqual(self.graph.number_of_nodes(), 3)
        self.assertEqual(self.graph.number_of_edges(), 3)

    def test_shortest_route(self):

        # Checking shortest route
        route, distance = find_shortest_route(
            self.graph, "A", "C"
        )

        self.assertEqual(route, ["A", "B", "C"])
        self.assertEqual(distance, 7)

    def test_invalid_route(self):

        # Checking invalid destination
        with self.assertRaises(nx.NodeNotFound):
            find_shortest_route(
                self.graph, "A", "Z"
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
