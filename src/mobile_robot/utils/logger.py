import csv
import os

class Logger :
    def __init__(self) :
        self.time = []
        self.x = []
        self.y = []
        self.psi = []

    def log(self,time,x,y,psi) :
        self.time.append(round(time,3))
        self.x.append(round(x,3))
        self.y.append(round(y,3))
        self.psi.append(round(psi,3))
    def save_csv(self, filepath) :
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, mode="w", newline= "") as file :
            writer = csv.writer(file)
            writer.writerow(["time","x","y","psi"])

            for i in range(len(self.time)) :
                writer.writerow([
                    self.time[i],
                    self.x[i],
                    self.y[i],
                    self.psi[i]
                ])

        