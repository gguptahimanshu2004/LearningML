import pandas as pd
import mysql.connector 
con = mysql.connector.connect(host = 'localhost', user = 'root' , password = '',database = 'world')
print(pd.read_sql_query("SELECT * FROM CITY where cOUNTRYcODE = 'ind' AND population <5000000",con))