# Import necessary Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Display settings
%matplotlib inline
pd.set_option('display.max_columns', None)

# Load CSV file
df = pd.read_csv('data.csv')

# Display First few rows 
print(df.head())


