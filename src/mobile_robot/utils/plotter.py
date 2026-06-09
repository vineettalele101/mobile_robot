import numpy as np
import matplotlib.pyplot as plt
from mobile_robot.utils.logger import Logger
import os


class Plotter:

    def __init__(self, logger):
        self.logger = logger

    # 1. Trajectory Plot (x vs y)

    def plot_trajectory(self, save_path=None, title="Trajectory"):

        # fallback path if none given
        if save_path is None:
            save_path = "plots/trajectory.png"

        # ONLY create folder if folder exists in path
        folder = os.path.dirname(save_path)

        if folder:  # prevents '' error
            os.makedirs(folder, exist_ok=True)
        
        logger = self.logger
        plt.figure()
        plt.plot(logger.x, logger.y)
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.title(title)
        plt.axis("equal")
        plt.grid(True)

        plt.savefig(save_path)
        plt.close()

 
    # 2. Time-series plots
    def plot_time_series(self,save_path=None,title="Time Series"):
        # fallback path if none given
        if save_path is None:
            save_path = "plots/time_series.png"

        # ONLY create folder if folder exists in path
        folder = os.path.dirname(save_path)

        if folder:  # prevents '' error
            os.makedirs(folder, exist_ok=True)

        logger = self.logger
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
        
        plt.title(title)
        plt.tight_layout()
        plt.savefig(save_path)
        plt.close()

    # 3. Heading Visualization
    def plot_heading(self,save_path=None,title="Heading"):

        # fallback path if none given
        if save_path is None:
            save_path = "plots/heading.png"

        # ONLY create folder if folder exists in path
        folder = os.path.dirname(save_path)

        if folder:  # prevents '' error
            os.makedirs(folder, exist_ok=True)

        logger = self.logger
        plt.figure()

        plt.plot(logger.x, logger.y)

        dx = np.cos(logger.psi)
        dy = np.sin(logger.psi)

        step = 25  # show every 5th point
        plt.quiver(
            logger.x[::step],
            logger.y[::step],
            np.cos(logger.psi[::step]),
            np.sin(logger.psi[::step]),
            scale=20
            )

        plt.xlabel("X")
        plt.ylabel("Y")
        plt.title(title)
        plt.axis("equal")
        plt.grid()
        plt.savefig(save_path)
        plt.close()
