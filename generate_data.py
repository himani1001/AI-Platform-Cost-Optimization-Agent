import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = pd.DataFrame({
    "resource_id": range(1, n + 1),
    "resource_type": np.random.choice(["VM", "Storage", "K8s", "Pipeline"], n),

    "cpu_usage": np.random.uniform(5, 95, n),
    "memory_usage": np.random.uniform(10, 90, n),
    "storage_gb": np.random.uniform(50, 1000, n),
    "data_processed_gb": np.random.uniform(10, 500, n),

    "uptime_hours": np.random.uniform(0, 24, n),
    "downtime_hours": np.random.uniform(0, 5, n),

    "cost_usd": np.random.uniform(20, 1000, n)
})

data.to_csv("cloud_data.csv", index=False)

print("✅ Synthetic data generated: cloud_data.csv")
print(data)
