from OtherStuff import Data, TrainLinearRegression

houseData = Data([[1, 2, 3, 4, 5],
             [1, 2, 3, 4, 5]
            ])
#houseData.showData()

model = TrainLinearRegression(houseData)
model.walkDown(0.5)

houseData.showDataWithLine(model.m, model.b)