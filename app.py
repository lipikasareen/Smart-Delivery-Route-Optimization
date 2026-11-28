import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

from src.graph import create_delivery_graph, find_shortest_route


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Smart Delivery Route Optimization",
    page_icon="🚚",
    layout="wide"
)


# TITLE
st.title("🚚 Smart Delivery Route Optimization")
st.write("Interactive delivery route planning and shortest path visualization.")


# LOAD DATA
locations = pd.read_csv("data/location.csv")
deliveries = pd.read_csv("data/deliveries.csv")
roads = pd.read_csv("data/roads.csv")

G = create_delivery_graph("data/roads.csv")


# SAMPLE COORDINATES FOR OUR DELIVERY ZONES
# These are illustrative coordinates, not actual delivery addresses.

coordinates = {
    "Warehouse": [28.6139, 77.2090],
    "North Zone": [28.7041, 77.1025],
    "South Zone": [28.5245, 77.1855],
    "East Zone": [28.6280, 77.2955],
    "West Zone": [28.6510, 77.0600]
}


# SIDEBAR
st.sidebar.header("Route Planner")

source = st.sidebar.selectbox(
    "Starting Location",
    list(G.nodes),
    index=list(G.nodes).index("Warehouse")
)

destination = st.sidebar.selectbox(
    "Destination",
    list(G.nodes),
    index=list(G.nodes).index("West Zone")
)


# SHORTEST ROUTE
route, distance = find_shortest_route(
    G, source, destination
)


# METRICS
col1, col2, col3 = st.columns(3)

col1.metric("Total Deliveries", len(deliveries))
col2.metric("Road Connections", len(roads))
col3.metric("Shortest Distance", distance)


# ROUTE DETAILS
st.subheader("📍 Optimized Delivery Route")

st.success(" → ".join(route))

st.write("**Starting Point:**", source)
st.write("**Destination:**", destination)
st.write("**Total Distance:**", distance)


# CREATE MAP
delivery_map = folium.Map(
    location=[28.6139, 77.2090],
    zoom_start=11,
    tiles="OpenStreetMap"
)


# ADD LOCATION MARKERS
for location in G.nodes:

    if location not in coordinates:
        continue

    lat, lon = coordinates[location]

    if location == source:
        marker_color = "green"

    elif location == destination:
        marker_color = "red"

    else:
        marker_color = "blue"

    folium.Marker(
        location=[lat, lon],
        popup=location,
        tooltip=location,
        icon=folium.Icon(color=marker_color)
    ).add_to(delivery_map)


# DRAW SHORTEST ROUTE
route_coordinates = [
    coordinates[place]
    for place in route
    if place in coordinates
]


if len(route_coordinates) > 1:

    folium.PolyLine(
        route_coordinates,
        color="red",
        weight=6,
        opacity=0.8,
        tooltip="Optimized Shortest Route"
    ).add_to(delivery_map)


# DISPLAY MAP
st.subheader("🗺️ Delivery Network Map")

st_folium(
    delivery_map,
    width=None,
    height=550,
    key="delivery_map"
)


# DELIVERY DATA
st.subheader("📦 Delivery Records")

st.dataframe(
    deliveries,
    use_container_width=True
)


# PRIORITY SUMMARY
st.subheader("📊 Delivery Priority Analysis")

priority_counts = deliveries["priority"].value_counts()

st.bar_chart(priority_counts)


# FOOTER
st.caption(
    "Smart Delivery Route Optimization System | "
    "Python • Pandas • NetworkX • Streamlit • Folium"
)