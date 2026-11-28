import pandas as pd
import time
import tracemalloc
import os

from graph import (
    create_delivery_graph,
    find_shortest_route,
    dijkstra_shortest_route,
    dijkstra_heap,
    benchmark_graph_sizes,
    generate_benchmark_graph,
    generate_graph,
    generate_shortest_route_graph,
    generate_priority_graph,
    generate_delivery_distance_graph,
    generate_performance_graph
)


# CREATE OUTPUT FOLDER

os.makedirs("outputs", exist_ok=True)


# START PERFORMANCE MONITORING

start_time = time.time()
tracemalloc.start()


# STEP 1: GREEDY DELIVERY SCHEDULING

def greedy_delivery_schedule(deliveries):

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    scheduled = deliveries.copy()

    scheduled["priority_rank"] = (
        scheduled["priority"].map(priority_order)
    )

    scheduled = scheduled.sort_values(
        by=["priority_rank", "distance_from_warehouse"]
    )

    print("\nSCHEDULING PERFORMANCE")
    print("-" * 40)

    print("Total Deliveries Scheduled:", len(scheduled))

    print(
        "Combined Delivery Distance:",
        scheduled["distance_from_warehouse"].sum()
    )

    return scheduled


print("=" * 55)
print("SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
print("=" * 55)


# STEP 2: LOAD CSV FILES

locations = pd.read_csv("data/location.csv")
deliveries = pd.read_csv("data/deliveries.csv")
roads = pd.read_csv("data/roads.csv")

print("\nSYSTEM SETUP SUCCESSFUL!")
print("-" * 55)


# STEP 3: DISPLAY AVAILABLE LOCATIONS

print("\n1. AVAILABLE LOCATIONS")
print("-" * 55)

print(locations.to_string(index=False))


# STEP 4: DISPLAY DELIVERY RECORDS

print("\n2. DELIVERY RECORDS")
print("-" * 55)

print(deliveries.to_string(index=False))


# STEP 5: DATA SUMMARY

print("\n3. DATA SUMMARY")
print("-" * 55)

print("Total Locations:", len(locations))
print("Total Deliveries:", len(deliveries))
print("Total Roads:", len(roads))


# STEP 6: CREATE DELIVERY GRAPH

G = create_delivery_graph("data/roads.csv")

print("\n4. GRAPH INFORMATION")
print("-" * 55)

print("Total Nodes:", G.number_of_nodes())
print("Total Edges:", G.number_of_edges())


# STEP 7: GENERATE DELIVERY NETWORK GRAPH

print("\nGENERATING GRAPH 1: DELIVERY NETWORK")

generate_graph(G)

print("Saved: outputs/delivery_network.png")


# STEP 8: NETWORKX SHORTEST ROUTE

print("\n5. NETWORKX SHORTEST ROUTE")
print("-" * 55)

source = "Warehouse"
destination = "West Zone"

networkx_start = time.perf_counter()

route, distance = find_shortest_route(
    G, source, destination
)

networkx_time = time.perf_counter() - networkx_start

print("Starting Point:", source)
print("Destination:", destination)

print("Optimized Route:", " -> ".join(route))
print("Total Distance:", distance)


# STEP 9: GENERATE SHORTEST ROUTE GRAPH

print("\nGENERATING GRAPH 2: SHORTEST ROUTE")

generate_shortest_route_graph(G, route)

print("Saved: outputs/shortest_route.png")


# STEP 10: MANUAL DIJKSTRA ALGORITHM

print("\n6. MANUAL DIJKSTRA ALGORITHM")
print("-" * 55)

dijkstra_start = time.perf_counter()

dijkstra_route, dijkstra_distance = (
    dijkstra_shortest_route(
        G, source, destination
    )
)

dijkstra_time = time.perf_counter() - dijkstra_start

print("Dijkstra Route:", " -> ".join(dijkstra_route))
print("Dijkstra Distance:", dijkstra_distance)


# STEP 10B: HEAP (PRIORITY QUEUE) DIJKSTRA ALGORITHM

print("\nHEAP DIJKSTRA ALGORITHM (MIN-HEAP)")
print("-" * 55)

heap_start = time.perf_counter()

heap_route, heap_distance = (
    dijkstra_heap(G, source, destination)
)

heap_time = time.perf_counter() - heap_start

print("Heap Dijkstra Route:", " -> ".join(heap_route))
print("Heap Dijkstra Distance:", heap_distance)
print("Heap Dijkstra Execution Time:", round(heap_time, 8), "seconds")

if heap_route == route and heap_distance == distance:
    print("Heap Verification: PASSED")
else:
    print("Heap Verification: FAILED")


# STEP 11: ALGORITHM PERFORMANCE COMPARISON

print("\n7. ALGORITHM PERFORMANCE COMPARISON")
print("-" * 55)

print(
    "NetworkX Execution Time:",
    round(networkx_time, 8), "seconds"
)

print(
    "Manual Dijkstra Execution Time:",
    round(dijkstra_time, 8), "seconds"
)

if route == dijkstra_route and distance == dijkstra_distance:

    print("Route Verification: PASSED")
    print("Both Algorithms Found the Same Shortest Route.")

else:

    print("Route Verification: FAILED")


# STEP 12: DELIVERY PRIORITY ANALYSIS

print("\n8. DELIVERY PRIORITY ANALYSIS")
print("-" * 55)

sorted_deliveries = greedy_delivery_schedule(deliveries)


# GREEDY SCHEDULING ANALYSIS

def avg_high_priority_position(df):
    positions = [
        i for i, (_, r) in enumerate(df.iterrows(), 1)
        if r["priority"] == "High"
    ]
    return sum(positions) / len(positions)

print("\nGREEDY SCHEDULING ANALYSIS")
print("-" * 40)
print(
    "Avg High-priority position (original order):",
    round(avg_high_priority_position(deliveries), 2)
)
print(
    "Avg High-priority position (greedy order):",
    round(avg_high_priority_position(sorted_deliveries), 2)
)

print(
    sorted_deliveries[
        [
            "delivery_id",
            "location",
            "priority",
            "distance_from_warehouse"
        ]
    ].to_string(index=False)
)


# STEP 13: GENERATE DELIVERY PRIORITY PIE CHART

print("\nGENERATING GRAPH 3: DELIVERY PRIORITY")

generate_priority_graph(deliveries)

print("Saved: outputs/delivery_priority.png")


# STEP 14: GENERATE DELIVERY DISTANCE BAR CHART

print("\nGENERATING GRAPH 4: DELIVERY DISTANCE")

generate_delivery_distance_graph(deliveries)

print("Saved: outputs/delivery_distance.png")


# STEP 15: DELIVERY PRIORITY SUMMARY

print("\n9. DELIVERY PRIORITY SUMMARY")
print("-" * 55)

for priority in ["High", "Medium", "Low"]:

    count = len(
        deliveries[deliveries["priority"] == priority]
    )

    print(priority, "Priority Deliveries:", count)


# STEP 16: GREEDY DELIVERY SCHEDULING

print("\n10. GREEDY DELIVERY SCHEDULING")
print("-" * 55)

for position, (_, row) in enumerate(
    sorted_deliveries.iterrows(), start=1
):

    print(
        "Stop:", position,
        "| Delivery ID:", row["delivery_id"],
        "| Location:", row["location"],
        "| Priority:", row["priority"],
        "| Distance:", row["distance_from_warehouse"]
    )


# STEP 17: GENERATE ALGORITHM PERFORMANCE GRAPH

print("\nGENERATING GRAPH 5: ALGORITHM PERFORMANCE")

generate_performance_graph(
    networkx_time,
    dijkstra_time
)

print("Saved: outputs/algorithm_performance.png")


# STEP 17B: GRAPH SIZE BENCHMARK

print("\nGRAPH SIZE BENCHMARK (MANUAL vs HEAP DIJKSTRA)")
print("-" * 55)

benchmark_results = benchmark_graph_sizes()

for n, manual_t, heap_t in benchmark_results:
    print(
        "Nodes:", n,
        "| Manual:", round(manual_t, 6), "sec",
        "| Heap:", round(heap_t, 6), "sec"
    )

generate_benchmark_graph(benchmark_results)

print("Saved: outputs/graph_size_benchmark.png")


# STEP 18: FINAL PERFORMANCE CALCULATION

end_time = time.time()

execution_time = end_time - start_time

current, peak = tracemalloc.get_traced_memory()

tracemalloc.stop()


# STEP 19: FINAL PROJECT SUMMARY

print("\n" + "=" * 55)
print("              FINAL PROJECT SUMMARY")
print("=" * 55)

print("Locations Processed:", len(locations))
print("Deliveries Processed:", len(deliveries))
print("Road Connections:", len(roads))

print("Graph Nodes:", G.number_of_nodes())
print("Graph Edges:", G.number_of_edges())

print("Shortest Route Distance:", distance)

print("Scheduled Deliveries:", len(sorted_deliveries))

print(
    "Current Memory Usage:",
    round(current / 1024, 2), "KB"
)

print(
    "Peak Memory Usage:",
    round(peak / 1024, 2), "KB"
)

print(
    "Execution Time:",
    round(execution_time, 4), "seconds"
)


# STEP 20: OUTPUT FILE SUMMARY

print("\nGENERATED GRAPH FILES")
print("-" * 55)

for filename in os.listdir("outputs"):

    if filename.endswith(".png"):
        print(filename)


print("\nPROJECT EXECUTED SUCCESSFULLY!")
print("=" * 55)