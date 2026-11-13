import pandas as pd

#df = pd.read_csv("CSV Files/dataset.csv")

#df = pd.read_csv("CSV Files/dataset.csv",sep = ",")

#df = pd.read_csv("CSV Files/dataset.csv",index_col = "cgpa")

#df = pd.read_csv("CSV Files/dataset.csv",header = 1)

df = pd.read_csv("CSV Files/dataset.csv", skiprows = [1,2],nrows = 100)



print(df)
print(df.info())
