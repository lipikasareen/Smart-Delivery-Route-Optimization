import pandas as pd
from graph import create_delivery_graph, find_shortest_route

print("=" * 55)
print("SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
print("=" * 55)


# STEP 1: LOAD CSV FILES

locations = pd.read_csv("data/location.csv")
deliveries = pd.read_csv("data/deliveries.csv")
roads = pd.read_csv("data/roads.csv")

print("\nSYSTEM SETUP SUCCESSFUL!")
print("-" * 55)


# STEP 2: DISPLAY AVAILABLE LOCATIONS

print("\n1. AVAILABLE LOCATIONS")
print("-" * 55)
print(locations.to_string(index=False))


# STEP 3: DISPLAY DELIVERY RECORDS

print("\n2. DELIVERY RECORDS")
print("-" * 55)
print(deliveries.to_string(index=False))


# STEP 4: DISPLAY TOTAL RECORDS

print("\n3. DATA SUMMARY")
print("-" * 55)

print("Total Locations:", len(locations))
print("Total Deliveries:", len(deliveries))
print("Total Roads:", len(roads))


# STEP 5: CREATE DELIVERY GRAPH

G = create_delivery_graph("data/roads.csv")

print("\n4. GRAPH INFORMATION")
print("-" * 55)

print("Total Nodes:", G.number_of_nodes())
print("Total Edges:", G.number_of_edges())


# STEP 6: SHORTEST ROUTE CALCULATION

print("\n5. SHORTEST ROUTE CALCULATION")
print("-" * 55)

source = "Warehouse"
destination = "West Zone"

route, distance = find_shortest_route(
    G, source, destination
)

print("Starting Point:", source)
print("Destination:", destination)
print("Optimized Route:", " -> ".join(route))
print("Total Distance:", distance)


# STEP 7: DELIVERY PRIORITY ANALYSIS

print("\n6. DELIVERY PRIORITY ANALYSIS")
print("-" * 55)

priority_order = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

deliveries["priority_rank"] = deliveries["priority"].map(
    priority_order
)

sorted_deliveries = deliveries.sort_values(
    by=["priority_rank", "distance_from_warehouse"]
)

print(sorted_deliveries[
    ["delivery_id", "location", "priority",
     "distance_from_warehouse"]
].to_string(index=False))


# STEP 8: DELIVERY PRIORITY SUMMARY

print("\n7. DELIVERY PRIORITY SUMMARY")
print("-" * 55)

for priority in ["High", "Medium", "Low"]:

    count = len(
        deliveries[deliveries["priority"] == priority]
    )

    print(priority, "Priority Deliveries:", count)


# STEP 9: DELIVERY SCHEDULING ORDER

print("\n8. DELIVERY SCHEDULING ORDER")
print("-" * 55)

for _, row in sorted_deliveries.iterrows():

    print(
        row["delivery_id"],
        "| Location:", row["location"],
        "| Priority:", row["priority"],
        "| Distance:", row["distance_from_warehouse"]
    )


# STEP 10: FINAL PROJECT SUMMARY

print("\n" + "=" * 55)
print("              FINAL PROJECT SUMMARY")
print("=" * 55)

print("Locations Processed:", len(locations))
print("Deliveries Processed:", len(deliveries))
print("Road Connections:", len(roads))
print("Graph Nodes:", G.number_of_nodes())
print("Graph Edges:", G.number_of_edges())
print("Shortest Route Distance:", distance)

print("\nPROJECT EXECUTED SUCCESSFULLY!")
print("=" * 55)
