# Real-Time Industrial SCADA Dashboard

## Overview
This project is a lightweight, multi-threaded Supervisory Control and Data Acquisition (SCADA) simulation built in Python. It demonstrates the use of Object-Oriented Programming (OOP) principles—specifically Inheritance and Polymorphism—to manage a fleet of virtual industrial machines. 

A live polling loop built with `tkinter` serves as the centralized human-machine interface (HMI), visualizing production metrics and equipment fault states in real-time.

## Key Engineering Features
* **Object-Oriented Architecture (Inheritance):** Utilizes a generic `BaseMachine` parent class that handles core state management (`is_running`, `has_fault`) and production tracking. 
* **Polymorphic Machine Fleet:** Extends the base class into highly specific child classes (`CNCMill`, `RoboticArm`, `ConveyorBelt`), each with unique production rates and physical attributes (e.g., tool wear, reach distance, belt speed).
* **Live Telemetry Polling:** Implements a localized clock-cycle using `tkinter.after()` to continuously query the physics engine of each machine and redraw the UI every 1000ms.
* **Visual Fault Management:** Features interactive sabotage triggers that instantly halt production on the affected machine thread and visually alert the operator with a dynamic red UI state, without interrupting the rest of the factory.

## Project Structure
* `machines.py` - Contains the Parent/Child class blueprints and the core physics/logic engines.
* `dashboard.py` - The centralized control node. Instantiates the machine objects, defines the graphical interface, and runs the continuous SCADA update loop.

## Installation & Usage
1. Clone the repository to your local machine.
2. Ensure you have Python 3.x installed (no external pip packages required; `tkinter` is built-in).
3. Run the dashboard:
   ```bash
   python dashboard.py
