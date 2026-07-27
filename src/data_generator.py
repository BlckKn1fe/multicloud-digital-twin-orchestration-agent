
import numpy as np
import pandas as pd

def generate_state():
    np.random.seed(30)
    return pd.DataFrame({
        'id':range(40),
        'cloud':np.random.choice(['AWS','Azure','GCP'],40),
        'cpu':np.random.rand(40),
        'memory':np.random.rand(40),
        'latency':np.random.uniform(1,40,40)
    })

def generate_tasks():
    np.random.seed(30)
    return pd.DataFrame({
        'demand':np.random.rand(100),
        'criticality':np.random.rand(100)
    })
