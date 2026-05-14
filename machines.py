import random

class BaseMachine:
    def __init__(self, machine_id, name):
        self.machine_id = machine_id
        self.name = name
        self.is_running = False
        self.parts_produced = 0
        
        # NEW: Industrial Fault State
        self.has_fault = False
        
    def start_machine(self):
        # A machine cannot start if it is broken!
        if self.has_fault == False:
            self.is_running = True
        
    def stop_machine(self):
        self.is_running = False

    # NEW: Sabotage and Repair methods
    def trigger_fault(self):
        self.has_fault = True
        self.is_running = False # A fault instantly stops production
        
    def clear_fault(self):
        self.has_fault = False
        
class CNCMill(BaseMachine):
    def __init__(self, machine_id, name, tool_wear_rate):
        # 'super()' reaches up to the Parent class and runs its __init__ so we don't have to rewrite it!
        super().__init__(machine_id, name)
        
        # Now we add the specific variable that ONLY the CNC Mill has
        self.tool_wear_rate = tool_wear_rate
        self.current_wear = 0.0

    def produce_part(self):
            if self.is_running == True:
                self.parts_produced += 1
                self.current_wear += self.tool_wear_rate
                print(f"{self.name} produced a part. Total parts: {self.parts_produced}. Current tool wear: {self.current_wear:.2f}")

class RoboticArm(BaseMachine):
    def __init__(self, machine_id, name, reach_distance):
        super().__init__(machine_id, name)
        self.reach_distance = reach_distance

    def move_item(self):
            if self.is_running == True:
                self.parts_produced += 1
                print(f"{self.name} moved an item. Total items moved: {self.parts_produced}. Reach distance: {self.reach_distance} meters")

class ConveyorBelt(BaseMachine):
    def __init__(self, machine_id, name, belt_speed):
        super().__init__(machine_id, name)
        self.belt_speed = belt_speed

    def run_belt(self):
            if self.is_running == True:
                self.parts_produced += 5  # Assume the belt moves 5 items per cycle
                print(f"{self.name} is running. Total items moved: {self.parts_produced}. Belt speed: {self.belt_speed} m/s")

