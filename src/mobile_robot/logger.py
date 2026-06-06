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

        