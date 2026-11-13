import pandas as pd

df = pd.read_json("CSV Files/students.json",orient = "columns")
print(df)