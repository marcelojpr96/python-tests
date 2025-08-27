import pandas as pd
from pandas.core.interchange.dataframe_protocol import DataFrame

"""
weather_data = pd.read_csv("weather_data.csv")

if not  weather_data.get("coolness", None) :
    print("oh no")
print(weather_data.columns)
#weather_data = weather_data.replace("Monday", "oh ya")
print(weather_data.at[0, "day"]) # shows whats on index 0 and column "day"

print(weather_data["temp"].max())
print(weather_data.temp.min())
temptoget = weather_data[weather_data["day"] == "Monday"]
value = temptoget["temp"][0]
print(( value * 1.8) +32)"""
"""temperatures = weather_data["temp"].to_list()
temp  = sum(temperatures) / len(temperatures)
print(weather_data["temp"].sum()/len(weather_data["temp"]))
print(temp,round(temp,2))"""
"""
turning the data into a dictionary
weather_dict = weather_data.to_dict('records')
print(weather_dict[0]["day"])
for entries in weather_dict:
    print(entries["day"])"""


"""
doing a bunch of things with the weatherdata
temps = []
temp = []
for obj in weather_data.iterrows():
    temps.append(obj[1]["temp"])
    temp.append(obj[1])
print(temps)
for i in range(len(temp[0])):
    print(temp[0][i], i)

print(temp[0]["temp"] , temp[0]["day"], temp[0]["condition"])"""

squirels = pd.read_csv("squirel_census.csv")

dict_colors = {}
for color in squirels["Primary Fur Color"]:
    if color not in dict_colors  :
        dict_colors[color] =1
    else :
        dict_colors[color] +=1

keys = list(dict_colors.keys())
print(keys)
dict_colors.pop(keys[0])
keys,values = dict_colors.keys(), dict_colors.values()
print(type(keys),values)
dict_colors = {"colors" : keys, "ammout" : values}
squirel_colors_data = pd.DataFrame.from_dict(dict_colors)
print(squirel_colors_data)
squirel_colors_data.to_csv("squirel_census_colors.csv")