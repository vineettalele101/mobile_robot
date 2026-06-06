import matplotlib.pyplot as plt
import numpy as np

class Plotter :

    def __init__(self,logger) :
        self.logger = logger

    # 1. Trajectory Plot (x vs y)

    def plot_trajectory(self,logger, title = "Trajectory"):
        plt.figure()
        plt.plot(logger.x,logger.y)
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.title(title)
        plt.axis("equal")
        plt.grid()
        plt.show()

    # 2. Time-series plots (x,y,psi vs time)

    def plot_time_series(self, logger):
        plt.figure()

        plt.subplot(3, 1, 1)
        plt.plot(logger.time, logger.x)
        plt.ylabel("X")
        plt.grid()

        plt.subplot(3, 1, 2)
        plt.plot(logger.time, logger.y)
        plt.ylabel("Y")
        plt.grid()

        plt.subplot(3, 1, 3)
        plt.plot(logger.time, logger.psi)
        plt.ylabel("Psi")
        plt.xlabel("Time")
        plt.grid()

        plt.suptitle("State vs Time")
        plt.show()

    # 3. Heading Visualization 

    def plot_heading(self, logger):
        plt.figure()

        plt.plot(logger.x, logger.y)

        dx = np.cos(logger.psi)
        dy = np.sin(logger.psi)

        plt.quiver(logger.x, logger.y, dx, dy, scale=20)

        plt.xlabel("X")
        plt.ylabel("Y")
        plt.title("Trajectory with Heading")
        plt.axis("equal")
        plt.grid()

        plt.show()
    
    # 4. Full Plot Analysis 

    def run_full_report(self, logger):
        self.plot_trajectory(logger, "Robot Trajectory (XY)")
        self.plot_time_series(logger)
        self.plot_heading(logger)
