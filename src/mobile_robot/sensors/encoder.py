import math
import numpy as np
from mobile_robot.config.config_loader import load_config


class WheelEncoder:
    def __init__(self,config) :
        self.config = config

        self.r = self.config["robot"]["wheel_radius"]

        self.cpr = self.config["encoders"]["cpr"]
        self.gearbox_ratio = self.config["encoders"]["gearbox_ratio"]

        self.noise_std = self.config["encoders"]["noise_std"]
        self.bias = self.config["encoders"]["bias"]

        self.quantization = self.config["encoders"]["quantization_enabled"]
        
        self.left_scale_factor = self.config["encoders"]["left_scale_factor"]
        self.right_scale_factor = self.config["encoders"]["right_scale_factor"]

    def angle_to_counts(self, wheel_angle) :
        ideal_counts = wheel_angle * self.cpr * self.gearbox_ratio / (2 * math.pi)

        return ideal_counts
    
    def counts_to_angle(self, counts) :
        wheel_angle = counts * (2 * math.pi) / (self.cpr * self.gearbox_ratio)

        return wheel_angle
    
    def angle_to_distance(self, wheel_angle) :
        distance = self.r * wheel_angle

        return distance
    
    def estimate_angular_velocity(self,current_counts, previous_counts,dt) :
        delta_counts = current_counts - previous_counts

        angular_displacement = self.counts_to_angle(delta_counts)

        if dt <= 0 :
            raise ValueError("dt must be positive")

        time_interval = dt
        
        angular_velocity = angular_displacement / time_interval

        return angular_velocity

    def estimate_linear_velocity(self,current_counts, previous_counts,dt) :
        delta_counts = current_counts - previous_counts

        angular_displacement = self.counts_to_angle(delta_counts)

        if dt <= 0 :
            raise ValueError("dt must be positive")

        time_interval = dt

        linear_displacement = self.angle_to_distance(angular_displacement)

        linear_velocity = linear_displacement / time_interval

        return linear_velocity
    
    def quantize_counts(self, ideal_counts) :
        if self.quantization == True :
            counts = round(ideal_counts)
        else :
            return ideal_counts

        return counts
    
    def get_encoder_measurement(self, wheel_angle) :
        ideal_counts = self.angle_to_counts(wheel_angle)

        # quantization 
        counts = self.quantize_counts(ideal_counts)

        return counts












