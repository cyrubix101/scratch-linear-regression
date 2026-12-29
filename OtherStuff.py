
import matplotlib.pyplot as plt
import random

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

    def showDataWithLine(self, m, b):
        x_values = self.data[0]
        y_values = self.data[1]

        line_x = [min(x_values), max(x_values)]
        line_y = [m * x + b for x in line_x]
        
        plt.scatter(x_values, y_values, label="Actual Points")
        # Plot the line
        plt.plot(line_x, line_y, color="red", label="y = mx + b")

        plt.xlabel("X")
        plt.ylabel("Y")
        plt.legend()
        plt.grid()
        plt.show()

    def getErrorOfLine(self, slope, yIntercept):
        xValues = self.data[0]
        size = len(xValues)
        yValuesLine = []
        for i in range(size):
            yValuesLine.append(slope * xValues[i] + yIntercept)
        loss = 0
        actualYValues = self.data[1]
        for i in range(size):
                loss += (actualYValues[i] - yValuesLine[i]) * (actualYValues[i] - yValuesLine[i])
        return loss / size

class TrainLinearRegression:
    def __init__(self, data):
        randomIndex1 = random.randint(0, len(data.data[0]) - 1)
        randomIndex2 = random.randint(0, len(data.data[0]) - 1)

        x1 = data.data[0][randomIndex1]
        y1 = data.data[1][randomIndex1]

        x2 = data.data[0][randomIndex2]
        y2 = data.data[1][randomIndex2]

        self.m = (y2 - y1) / (x2 - x1)
        self.b = y1 - self.m * x1

        self.data = data
    def walkDown(self, learningRate):
        currentLoss = self.data.getErrorOfLine(self.m, self.b)
        best = currentLoss + 1
        while (abs(currentLoss - best) > 0.000001 or learningRate > 0.000001):
            currentLoss = self.data.getErrorOfLine(self.m, self.b)
            path1 = self.data.getErrorOfLine(self.m + learningRate, self.b + learningRate)
            path2 = self.data.getErrorOfLine(self.m + learningRate, self.b - learningRate)
            path3 = self.data.getErrorOfLine(self.m - learningRate, self.b + learningRate)
            path4 = self.data.getErrorOfLine(self.m - learningRate, self.b - learningRate)
            path5 = self.data.getErrorOfLine(self.m + learningRate, self.b)
            path6 = self.data.getErrorOfLine(self.m - learningRate, self.b)
            path7 = self.data.getErrorOfLine(self.m, self.b + learningRate)
            path8 = self.data.getErrorOfLine(self.m, self.b - learningRate)
            best = min(currentLoss, path1, path2, path3, path4, path5, path6, path7, path8)

            if (currentLoss != best):
                if (path1 == best) :
                    self.m += learningRate
                    self.b += learningRate
                if (path2 == best) :
                    self.m += learningRate
                    self.b -= learningRate
                if (path3 == best) :
                    self.m -= learningRate
                    self.b += learningRate
                if (path4 == best) :
                    self.m -= learningRate
                    self.b -= learningRate
                if (path5 == best) :
                    self.m += learningRate
                if (path6 == best) :
                    self.m -= learningRate
                if (path7 == best) :
                    self.b += learningRate
                if (path8 == best) :
                    self.b -= learningRate
                print("M: " + str(self.m) + "    ~     B: " + str(self.b))
            else :
                learningRate /= 2
        
        if (currentLoss == best):
            return [self.m, self.b]
    
        