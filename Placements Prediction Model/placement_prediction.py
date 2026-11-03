import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler, MinMaxScaler

from sklearn.linear_model import LogisticRegression
df = pd.read_csv(r"C:/Users/Himanshu/Desktop/himanshu/Learning Pandas/Placements Data/placementdata.csv")



# Data Preprocessing

df = df.iloc[0:100,[1,5,11]]
df["PlacementStatus"]=df["PlacementStatus"].replace({"NotPlaced":0 , "Placed":1})
df["PlacementStatus"]=df["PlacementStatus"].astype(int)
print(df)
print(df.info())
'''df = df.iloc[0:2000,[3,20,24]]

df = df.replace({
    "Not Placed": 0,
    "Placed": 1
})
df["placement_status"] = df["PlacementStatus"].astype(int)

pri0nt(df)'''
plt.scatter(df["CGPA"],df["AptitudeTestScore"],c =df['PlacementStatus'])

plt.show()

# Extract input and output columns

x = df.iloc[:,0:2]
y = df.iloc[:,-1]

# Train test split

X_train , X_test , y_train , y_test = train_test_split(x,y,test_size = 0.1)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

clf = LogisticRegression()
clf.fit(X_train , y_train)

y_pred = clf.predict(X_test)

# Calculate Accuracy

accuracy = accuracy_score(y_test,y_pred)
print(f"Accuracy : {accuracy}")

print(df["PlacementStatus"].unique())
print(df["PlacementStatus"].dtype)