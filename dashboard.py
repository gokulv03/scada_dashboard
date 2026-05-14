import tkinter as tk
from machines import CNCMill, RoboticArm, ConveyorBelt

# 1. BUILD THE FLEET (Instantiating the Objects)
cnc = CNCMill("CNC-01", "Titanium Auto-Lathe", 0.05)
robot = RoboticArm("ROB-02", "Assembly Arm", 1.5)
belt = ConveyorBelt("BELT-03", "Main Transfer Line", 2.0)

# 2. SETUP THE GUI WINDOW
root = tk.Tk()
root.title("Factory SCADA Dashboard")
root.geometry("450x600")

# ==========================================
# 3. MACHINE CONTROLS (The UI Elements)
# ==========================================

# --- CNC MILL ---
tk.Label(root, text="-"*40).pack()
cnc_label = tk.Label(root, text=cnc.name, font=("Arial", 14, "bold"))
cnc_label.pack()

cnc_stats = tk.Label(root, text=f"Parts Produced: {cnc.parts_produced}")
cnc_stats.pack()

btn_start_cnc = tk.Button(root, text="Start CNC", command=cnc.start_machine, bg="green", fg="white")
btn_start_cnc.pack(pady=2)

btn_stop_cnc = tk.Button(root, text="Stop CNC", command=cnc.stop_machine, bg="red", fg="white")
btn_stop_cnc.pack(pady=2)

btn_fault_cnc = tk.Button(root, text="⚠️ Sabotage CNC", command=cnc.trigger_fault, bg="orange", fg="black")
btn_fault_cnc.pack(pady=2)

# --- ROBOTIC ARM ---
tk.Label(root, text="-"*40).pack()
robot_label = tk.Label(root, text=robot.name, font=("Arial", 14, "bold"))
robot_label.pack()

robot_stats = tk.Label(root, text=f"Items Moved: {robot.parts_produced}")
robot_stats.pack()

btn_start_robot = tk.Button(root, text="Start Robot", command=robot.start_machine, bg="green", fg="white")
btn_start_robot.pack(pady=2)

btn_stop_robot = tk.Button(root, text="Stop Robot", command=robot.stop_machine, bg="red", fg="white")
btn_stop_robot.pack(pady=2)

# --- CONVEYOR BELT ---
tk.Label(root, text="-"*40).pack()
belt_label = tk.Label(root, text=belt.name, font=("Arial", 14, "bold"))
belt_label.pack()

belt_stats = tk.Label(root, text=f"Items Moved: {belt.parts_produced}")
belt_stats.pack()

btn_start_belt = tk.Button(root, text="Start Belt", command=belt.start_machine, bg="green", fg="white")
btn_start_belt.pack(pady=2)

btn_stop_belt = tk.Button(root, text="Stop Belt", command=belt.stop_machine, bg="red", fg="white")
btn_stop_belt.pack(pady=2)
tk.Label(root, text="-"*40).pack()

# ==========================================
# 4. THE LIVE SCADA POLLING LOOP
# ==========================================
def update_dashboard():
    # 1. Fire the physics engines
    cnc.produce_part()
    robot.move_item()
    belt.run_belt()
    
    # 2. Update the CNC UI with Fault Logic
    if cnc.has_fault == True:
        cnc_stats.config(text="ERROR: MACHINE FAULTED", bg="red", fg="white")
    else:
        cnc_stats.config(text=f"Parts Produced: {cnc.parts_produced} | Tool Wear: {cnc.current_wear:.2f}", bg="SystemButtonFace", fg="black")
    
    # 3. Update the Robot and Belt UI
    robot_stats.config(text=f"Items Moved: {robot.parts_produced} | Reach: {robot.reach_distance}m")
    belt_stats.config(text=f"Items Moved: {belt.parts_produced} | Speed: {belt.belt_speed}m/s")
    
    # 4. Loop this function every 1000 milliseconds (1 second)
    root.after(1000, update_dashboard)

# ==========================================
# 5. RUN THE APPLICATION
# ==========================================
# Trigger the first loop update before starting the main UI
update_dashboard()
root.mainloop()