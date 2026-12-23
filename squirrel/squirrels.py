import pandas

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
gray_data_count = len(data[data["Primary Fur Color"] == "Gray"])
print(gray_data_count)
cinnamon_data_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
print(cinnamon_data_count)
black_data_count = len(data[data["Primary Fur Color"] == "Black"])
print(black_data_count)

data_dict = {
    "fur colour": ["Gray","Cinnamon","Black"],
    "number":[gray_data_count,cinnamon_data_count,black_data_count]
}

dF = pandas.DataFrame(data_dict)
dF.to_csv("squirrel_count.csv")