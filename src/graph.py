import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os
import time
import random
import heapq


# CREATE OUTPUT FOLDER

os.makedirs("outputs", exist_ok=True)


# STEP 1: CREATE DELIVERY NETWORK GRAPH

def create_delivery_graph(roads_file):

    roads = pd.read_csv(roads_file)

    G = nx.Graph()

    for _, row in roads.iterrows():

        G.add_edge(
            row["source"],
            row["destination"],
            weight=float(row["distance"])
        )

    return G


# STEP 2: NETWORKX SHORTEST ROUTE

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


# STEP 3: MANUAL DIJKSTRA ALGORITHM

def dijkstra_shortest_route(G, source, destination):

    if source not in G:
        raise nx.NodeNotFound(f"Source {source} not found")

    if destination not in G:
        raise nx.NodeNotFound(f"Destination {destination} not found")

    distances = {
        node: float("inf") for node in G.nodes
    }

    previous = {
        node: None for node in G.nodes
    }

    distances[source] = 0

    unvisited = set(G.nodes)

    while unvisited:

        current = min(
            unvisited,
            key=lambda node: distances[node]
        )

        if distances[current] == float("inf"):
            break

        unvisited.remove(current)

        if current == destination:
            break

        for neighbor in G.neighbors(current):

            if neighbor in unvisited:

                new_distance = (
                    distances[current]
                    + G[current][neighbor]["weight"]
                )

                if new_distance < distances[neighbor]:

                    distances[neighbor] = new_distance
                    previous[neighbor] = current

    if distances[destination] == float("inf"):

        raise nx.NetworkXNoPath(
            f"No route exists between {source} and {destination}"
        )

    route = []
    current = destination

    while current is not None:

        route.append(current)
        current = previous[current]

    route.reverse()

    return route, distances[destination]


# STEP 3B: HEAP (PRIORITY QUEUE) DIJKSTRA ALGORITHM

def dijkstra_heap(G, source, destination):

    if source not in G:
        raise nx.NodeNotFound(f"Source {source} not found")

    if destination not in G:
        raise nx.NodeNotFound(f"Destination {destination} not found")

    distances = {node: float("inf") for node in G.nodes}
    previous = {node: None for node in G.nodes}

    distances[source] = 0

    heap = [(0, source)]
    visited = set()

    while heap:

        current_distance, current = heapq.heappop(heap)

        if current in visited:
            continue

        visited.add(current)

        if current == destination:
            break

        for neighbor in G.neighbors(current):

            new_distance = (
                current_distance
                + G[current][neighbor]["weight"]
            )

            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance
                previous[neighbor] = current

                heapq.heappush(heap, (new_distance, neighbor))

    if distances[destination] == float("inf"):

        raise nx.NetworkXNoPath(
            f"No route exists between {source} and {destination}"
        )

    route = []
    current = destination

    while current is not None:

        route.append(current)
        current = previous[current]

    route.reverse()

    return route, distances[destination]


# STEP 3C: GRAPH SIZE BENCHMARK (MANUAL vs HEAP DIJKSTRA)

def benchmark_graph_sizes(sizes=(50, 200, 500)):

    results = []

    for n in sizes:

        H = nx.gnm_random_graph(n, n * 4, seed=1)

        if not nx.is_connected(H):
            continue

        for u, v in H.edges:
            H[u][v]["weight"] = random.Random(u * 1000 + v).randint(1, 20)

        start = time.perf_counter()
        dijkstra_shortest_route(H, 0, n - 1)
        manual_time = time.perf_counter() - start

        start = time.perf_counter()
        dijkstra_heap(H, 0, n - 1)
        heap_time = time.perf_counter() - start

        results.append((n, manual_time, heap_time))

    return results


# STEP 4: DELIVERY NETWORK GRAPH

def generate_graph(G):

    plt.figure(figsize=(10, 7))

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=2000,
        font_size=10,
        font_weight="bold",
        edge_color="gray"
    )

    edge_labels = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels
    )

    plt.title("Smart Delivery Network Graph")
    plt.savefig("outputs/delivery_network.png", dpi=300, bbox_inches="tight")
    plt.show()
    plt.close()


# STEP 5: SHORTEST ROUTE GRAPH

def generate_shortest_route_graph(G, route):

    plt.figure(figsize=(10, 7))

    pos = nx.spring_layout(G, seed=42)

    route_edges = list(zip(route, route[1:]))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=2000,
        edge_color="gray",
        font_weight="bold"
    )

    nx.draw_networkx_nodes(
        G,
        pos,
        nodelist=route,
        node_color="orange",
        node_size=2200
    )

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=route_edges,
        edge_color="red",
        width=3
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=nx.get_edge_attributes(G, "weight")
    )

    plt.title("Optimized Shortest Delivery Route")

    plt.savefig(
        "outputs/shortest_route.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


# STEP 6: DELIVERY PRIORITY PIE CHART

def generate_priority_graph(deliveries):

    priority_counts = (
        deliveries["priority"]
        .value_counts()
        .reindex(["High", "Medium", "Low"], fill_value=0)
    )

    plt.figure(figsize=(8, 6))

    plt.pie(
        priority_counts,
        labels=priority_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Delivery Priority Distribution")

    plt.savefig(
        "outputs/delivery_priority.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


# STEP 7: DELIVERY DISTANCE BAR CHART

def generate_delivery_distance_graph(deliveries):

    distance_data = (
        deliveries.groupby("location")["distance_from_warehouse"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    plt.bar(
        distance_data.index,
        distance_data.values
    )

    plt.xlabel("Delivery Locations")
    plt.ylabel("Total Distance")
    plt.title("Total Delivery Distance by Location")

    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()

    plt.savefig(
        "outputs/delivery_distance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


# STEP 8: ALGORITHM PERFORMANCE COMPARISON

def generate_performance_graph(networkx_time, dijkstra_time):

    algorithms = [
        "NetworkX",
        "Manual Dijkstra"
    ]

    execution_times = [
        networkx_time,
        dijkstra_time
    ]

    plt.figure(figsize=(8, 6))

    bars = plt.bar(
        algorithms,
        execution_times
    )

    plt.ylabel("Execution Time (Seconds)")
    plt.xlabel("Algorithms")

    plt.title("Shortest Path Algorithm Performance Comparison")

    for bar, value in zip(bars, execution_times):

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.8f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    plt.savefig(
        "outputs/algorithm_performance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


# STEP 9: GRAPH SIZE BENCHMARK CHART

def generate_benchmark_graph(results):

    sizes = [r[0] for r in results]
    manual_times = [r[1] for r in results]
    heap_times = [r[2] for r in results]

    plt.figure(figsize=(8, 6))

    plt.plot(sizes, manual_times, marker="o", label="Manual Dijkstra (O(V^2))")
    plt.plot(sizes, heap_times, marker="s", label="Heap Dijkstra (O((V+E) log V))")

    plt.xlabel("Number of Nodes")
    plt.ylabel("Execution Time (Seconds)")
    plt.title("Dijkstra Performance for Different Graph Sizes")
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        "outputs/graph_size_benchmark.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()