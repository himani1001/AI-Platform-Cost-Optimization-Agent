import pandas as pd
from sklearn.cluster import KMeans
import numpy as np

def run_agent():

    data = pd.read_csv("cloud_data.csv")

    data["idle_vm"] = (data["resource_type"] == "VM") & (data["cpu_usage"] < 20)

    data["wasted_storage"] = data["storage_gb"] - data["data_processed_gb"]

    data["low_data_usage"] = data["data_processed_gb"] < 100

    data["high_downtime"] = data["downtime_hours"] > 2

    # Identify unnecessary data ingestion
    data["useful_data"] = data["data_processed_gb"] * np.random.uniform(0.3, 0.7)
    
    data["unnecessary_data"] = data["data_processed_gb"] - data["useful_data"]

    features = data[["cpu_usage", "memory_usage", "cost_usd"]]

    kmeans = KMeans(n_clusters=3, random_state=42)
    data["cluster"] = kmeans.fit_predict(features)

    def recommend(row):
        if row["idle_vm"]:
            return "Deallocate or shutdown idle VM"
        elif row["wasted_storage"] > 300:
            return "Archive or reduce unused storage"
        elif row["low_data_usage"]:
            return "Reduce unnecessary data ingestion (optimize pipelines)"
        elif row["high_downtime"]:
            return "Investigate downtime (network/K8s optimization)"
        elif row["cluster"] == 2:
            return "Right-size resources (over-provisioned)"
        else:
            return "Resource running optimally"

    data["recommendation"] = data.apply(recommend, axis=1)

    def calculate_savings(row):
        if row["idle_vm"]:
            return row["cost_usd"] * 0.8
        elif row["wasted_storage"] > 300:
            return row["cost_usd"] * 0.5
        elif row["low_data_usage"]:
            return row["cost_usd"] * 0.3
        else:
            return 0

    data["potential_savings"] = data.apply(calculate_savings, axis=1)

    def explain(row):
        return f"""
Resource {row['resource_id']} is costing ${row['cost_usd']:.2f}.
CPU usage is {row['cpu_usage']:.1f}% and storage used is {row['storage_gb']:.1f}GB.
Recommendation: {row['recommendation']}
"""

    data["insight"] = data.apply(explain, axis=1)

    return data
