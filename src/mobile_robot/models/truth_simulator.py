from mobile_robot.models import kinematics
from mobile_robot.config.config_loader import load_config

config = load_config("config/robot.yaml")

class TruthSimulator: 
    def __init__(self,config) :
        self.config = config
        self.r = self.config["robot"]["wheel_radius"]
        self.d = self.config["robot"]["wheel_separation"] / 2
        self.x = self.config["simulation"]["initial_pose"]["x"]
        self.y = self.config["simulation"]["initial_pose"]["y"]
        self.psi = self.config["simulation"]["initial_pose"]["psi"]
        self.time = 0.0
        self.dt = self.config["simulation"]["dt"]
        self.left_angle = 0.0
        self.right_angle = 0.0

    def step(self,omega_l,omega_r) :
        u,omega = kinematics.forward_kinematics(self.r,self.d,omega_l,omega_r)

        dt = self.dt
        
        if dt <= 0:
            raise ValueError("dt must be positive")
        
        self.left_angle += omega_l * dt
        self.right_angle += omega_r * dt

        updated_pose = kinematics.propagate_pose(self.x,self.y,self.psi,u,omega,dt)
        
        self.x,self.y,self.psi = updated_pose

        if self.config["simulation"]["verbose"]:
            print("u =", u, "omega =", omega)
            print("Updated pose =", updated_pose)

        self.time += dt
        return updated_pose
    
    def reset(self):
        self.x = self.config["simulation"]["initial_pose"]["x"]
        self.y = self.config["simulation"]["initial_pose"]["y"]
        self.psi = self.config["simulation"]["initial_pose"]["psi"]

        self.left_angle = 0.0
        self.right_angle = 0.0

        self.time = 0.0


'''  
sim = TruthSimulator(config)


Just to quickly verify if our truth_simulator is working or not.
# Verifying Straight Line Motion 
for i in range(5):
    sim.step(10.0, 10.0)

print(sim.x, sim.y, sim.psi)
'''

'''
# Verifying In Place Rotation 
for i in range(5):
    sim.step(10.0,-10.0)

print(sim.x,sim.y,sim.psi)
'''

'''
# Verifying Rotational Motion
for i in range(5):
    sim.step(10.0,5.0)

print(sim.x,sim.y,sim.psi)
'''