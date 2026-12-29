from OtherStuff import Data, TrainLinearRegression

##example with sample points from y = x
houseData = Data([[1, 2, 3, 4, 5],
             [1, 2, 3, 4, 5]
            ])
#houseData.showData()

model = TrainLinearRegression(houseData)
model.walkDown(0.5)

houseData.showDataWithLine(model.m, model.b)

# #larger example with sample points from Generated CO2 data
# import csv

# points = [[], []]

# with open("mauna_loa_annual_co2.csv", "r") as file:
#     reader = csv.reader(file)
#     next(reader)  # Skip headers

#     for row in reader:
#         points[0].append(float(row[0]))
#         points[1].append(float(row[1]))

# CO2data = Data(points)
# largerModel = TrainLinearRegression(CO2data)
# result = largerModel.walkDown(0.01)
# CO2data.showDataWithLine(result[0], result[1])
