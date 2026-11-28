
import pandas as pd
import networkx as nx


def create_delivery_graph(roads_file):

    roads = pd.read_csv(roads_file)

    G = nx.Graph()

    for _, row in roads.iterrows():

        G.add_edge(
            row["source"],
            row["destination"],
            weight=row["distance"]
        )

    return G


def find_shortest_route(G, source, destination):

    route = nx.shortest_path(
        G,
        source=source,
        target=destination,
        weight="weight"
    )

    distance = nx.shortest_path_length(
        G,
        source=source,
        target=destination,
        weight="weight"
    )

    return route, distance
