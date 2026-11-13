import pandas as pd
import requests


#df = pd.DataFrame(response.json()['results']).info()

df = pd.DataFrame()
for i in range(500,502):
    response = requests.get("https://api.themoviedb.org/3/movie/top_rated?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US&page={}".format(i))
    temp_df = pd.DataFrame(response.json()['results'])[['id' , 'title' , 'overview' ,'release_date','popularity','vote_average','vote_count']]
    df = pd.concat([df,temp_df] , ignore_index = True)

print(df.shape)
df.to_csv('movies2.csv')