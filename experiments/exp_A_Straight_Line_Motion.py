from mobile_robot.truth_simulator import TruthSimulator
from mobile_robot.logger import Logger
from mobile_robot.plotter import Plotter
from mobile_robot.config_loader import load_config
# Experiment A Straight Line Motion

config = load_config("config/robot.yaml")
sim = TruthSimulator(config)
logger = Logger()
plotter = Plotter(logger)

for _ in range(1000):
    sim.step(10.0, 10.0)
    logger.log(
        sim.time,
        sim.x,
        sim.y,
        sim.psi
    )

plotter.run_full_report(logger)

