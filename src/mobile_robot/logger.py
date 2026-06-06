class Logger :
    def __init__(self) :
        self.time = []
        self.x = []
        self.y = []
        self.psi = []

    def log(self,time,x,y,psi) :
        self.time.append(time)
        self.x.append(x)
        self.y.append(y)
        self.psi.append(psi)
        