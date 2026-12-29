
import matplotlib.pyplot as plt

class Data:
    def __init__(self, array):
        self.data = array
    def showData(self):
        plt.plot(self.data[0], self.data[1])
        plt.title('Line Plot of x vs y')
        plt.xlabel('X axis')
        plt.ylabel('Y axis')
        plt.grid(True)
        plt.show()

    def getErrorOfLine(self, slope, yIntercept):
        xValues = self.data[0]
        yValuesLine = []
        for i in range(xValues.length):
            yValuesLine.append(slope * xValues[i] + yIntercept)
        loss = 0
        actualYValues = self.data[1]
        for i in range(yValuesLine.length):
                loss += (actualYValues[i] - yValuesLine[i])^2
        return loss
        