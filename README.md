# SMART DELIVERY ROUTE OPTIMIZATION SYSTEM

## 1. PROJECT OVERVIEW

The Smart Delivery Route Optimization System is a Python-based application developed to manage delivery locations, process delivery records and calculate efficient routes between different locations.

The system uses Graph Data Structures and Shortest Path Algorithms to represent road connections and determine the shortest routes based on distance.

It also provides an interactive map visualization and a delivery analytics dashboard using Streamlit and Folium.

## 2. PROJECT OBJECTIVES

- To represent delivery locations using Graph Data Structures.
- To establish road connections between different locations.
- To calculate shortest routes using distance-based weights.
- To process delivery records using Pandas.
- To visualize delivery networks through interactive maps.
- To display delivery records and analyze delivery priorities.
- To demonstrate the practical application of Data Structures and Algorithms.

## 3. TECHNOLOGIES AND LIBRARIES USED

The following technologies and Python libraries are used:

- **Python:** Main programming language.
- **Pandas:** Used for reading and processing CSV datasets.
- **NetworkX:** Used to create graphs and calculate shortest paths.
- **Streamlit:** Used to develop the interactive web application.
- **Folium:** Used to create interactive maps.
- **Streamlit-Folium:** Used to display Folium maps in Streamlit.
- **CSV:** Used to store location, road and delivery information.

## 4. PROJECT FOLDER STRUCTURE

The project is organised into the following folders and files:

```
Smart_Delivery_Route_Optimization/
│
├── data/
│   ├── deliveries.csv
│   ├── location.csv
│   └── roads.csv
│
├── docs/
│   └── phase1_design.txt
│
├── results/
│   └── execution_results.txt
│
├── screenshots/
│   ├── main_execution.png
│   ├── test_results.png
│   ├── map_north_zone.png
│   ├── map_south_zone.png
│   ├── map_east_zone.png
│   ├── map_west_zone.png
│   ├── delivery_records.png
│   └── delivery_priority_graph.png
│
├── src/
│   ├── graph.py
│   └── main.py
│
├── tests/
│   └── test_graph.py
│
├── app.py
└── README.md
```

## 5. DATA STRUCTURES AND ALGORITHMS

### Graph Data Structure

A graph is used to represent the delivery network. Each delivery location is represented as a node, while road connections between locations are represented as edges.

### Weighted Graph

Each road connection contains a distance value that acts as the weight of the edge. These weights help determine the distance between locations.

### Shortest Path Algorithm

The NetworkX shortest path functionality is used to calculate the shortest route between the selected starting location and destination based on road distances.

### Data Processing

Pandas is used to read, organise and process delivery records and location information stored in CSV files.

## 6. PROJECT LOCATIONS

The delivery network consists of five locations:

1. Warehouse
2. North Zone
3. South Zone
4. East Zone
5. West Zone

The road network contains six connections between these locations.

## 7. MAIN APPLICATION FEATURES

- Interactive delivery network map.
- Selection of starting and destination locations.
- Route visualization between selected locations.
- Shortest route distance calculation.
- Delivery records display.
- Delivery priority analysis through bar graphs.
- Graph-based representation of the road network.
- Interactive dashboard developed using Streamlit.

## 8. TESTING

The project includes unit testing to verify the correctness of graph creation and shortest route calculations.

The following test cases were executed:

1. **Graph Creation Test:** Checks whether the delivery graph is created correctly.
2. **Shortest Route Test:** Checks whether the shortest route is calculated successfully.
3. **Invalid Route Test:** Checks the handling of invalid route requests.

### Testing Results

All three test cases passed successfully.

**Total Test Cases: 3**

**Passed: 3**

**Failed: 0**

## 9. HOW TO INSTALL AND RUN THE PROJECT

### Step 1: Install Required Libraries

Open the VS Code terminal and execute:

```
pip install pandas networkx streamlit folium streamlit-folium
```

### Step 2: Run the Main Python Program

Execute the following command:

```
python src/main.py
```

### Step 3: Run the Streamlit Application

Execute:

```
streamlit run app.py
```

The application will open in a web browser and display the interactive delivery dashboard.

## 10. PROJECT OUTPUT

The project successfully processes 20 delivery records and creates a delivery network containing:

- Total Delivery Records: 20
- Total Locations: 5
- Total Road Connections: 6
- Graph Nodes: 5
- Graph Edges: 6
- Shortest Route Distance: 11

The application displays an interactive map with different delivery locations and routes. It also provides delivery records and priority analysis through graphical representations.

The three unit tests were successfully executed, confirming the basic functionality of the graph creation and shortest route operations.

## 11. CONCLUSION

The Smart Delivery Route Optimization System demonstrates the practical application of Data Structures and Algorithms in a real-world delivery network.

The project uses weighted graphs to represent road connections and shortest path algorithms to calculate efficient routes between different locations. Pandas helps in managing delivery information, while Streamlit and Folium provide an interactive platform for map visualization and delivery analysis.

The system successfully integrates graph-based route optimization, CSV data processing, unit testing and interactive visualization into a single Python application.

Through this project, the concepts of graphs, weighted edges, shortest path calculation and data processing are implemented practically. The project also provides a foundation for developing more advanced delivery management systems in the future.

---

**PROJECT TITLE:** Smart Delivery Route Optimization System

**PROGRAMMING LANGUAGE:** Python

**APPLICATION FRAMEWORK:** Streamlit

**DOMAIN:** Data Structures and Algorithms

