from mobile_robot.config.config_loader import load_config
from mobile_robot.sensors.encoder import WheelEncoder
from mobile_robot.models import kinematics


config = load_config("config/robot.yaml")

class WheelOdometry:
    def __init__(self, config) :
        self.config = config
        self.encoder = WheelEncoder(config)
    
        self.r = self.config["robot"]["wheel_radius"]
        self.d = self.config["robot"]["wheel_separation"] / 2
        self.x = self.config["simulation"]["initial_pose"]["x"]
        self.y = self.config["simulation"]["initial_pose"]["y"]
        self.psi = self.config["simulation"]["initial_pose"]["psi"]
        self.time = 0.0
        self.dt = self.config["simulation"]["dt"]

        self.previous_left_counts = 0.0
        self.previous_right_counts = 0.0


    def step(self,left_counts,right_counts) :
             
        dt = self.dt

        if dt <= 0:
            raise ValueError("dt must be positive") 

        omega_l = self.encoder.estimate_angular_velocity(
                left_counts,self.previous_left_counts,dt)

        omega_r = self.encoder.estimate_angular_velocity(
                right_counts,self.previous_right_counts,dt)
        
        u,omega = kinematics.forward_kinematics(self.r,self.d,omega_l,omega_r)

        updated_pose = kinematics.propagate_pose(self.x,self.y,self.psi,u,omega,dt)
        self.x,self.y,self.psi = updated_pose

        self.time += dt

        self.previous_left_counts = left_counts
        self.previous_right_counts = right_counts

        return updated_pose
    
    def reset(self):
        self.x = self.config["simulation"]["initial_pose"]["x"]
        self.y = self.config["simulation"]["initial_pose"]["y"]
        self.psi = self.config["simulation"]["initial_pose"]["psi"]
        self.time = 0.0
        self.previous_left_counts = 0.0
        self.previous_right_counts = 0.0
        

'''             
sim = WheelOdometry(config)


# Just to quickly verify if our WheelOdometry is working or not.
# Verifying Straight Line Motion

for i in range(5):
    counts = (i+1)*10
    sim.step(counts,counts)

print(sim.x,sim.y,sim.psi)

'''    
    