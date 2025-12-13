import json
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  

file_path = os.path.join(BASE_DIR, 'data', 'mathElements.json')

with open(file_path, "r") as file:
    elements = json.load(file)
file.close()

nodes = []
edges = []

for element in elements:
    if 'type' in element:
        if element['type'] == 'node':
            if 'data' in element:
                nodes.append(element)

        if element['type'] == 'edge':
            if 'data' in element:
                edges.append(element)

pd.DataFrame([{"id": n["data"]["id"], "label": n["data"]["label"],"x": n["position"]["x"], "y": n["position"]["y"]} for n in nodes]).to_csv("nodes_math.csv", index=False)

pd.DataFrame([{"id": e["data"]["id"],"source": e["data"]["source"], "target": e["data"]["target"]} for e in edges]).to_csv("edges_math.csv", index=False)

