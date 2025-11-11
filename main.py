# main.py
import config
from simulation import InfermonSimulator
# Make sure to import the new function name!
from visualization import create_enhanced_animation
import numpy as np

def run():
    print("--- Starting Infermon Simulation (Enhanced) ---")
    
    simulator = InfermonSimulator()
    
    history = []
    for step in range(config.TIMESTEPS):
        simulator.step()
        history.append(np.copy(simulator.C))
        
        if (step + 1) % 20 == 0:
            print(f"Completed step {step + 1}/{config.TIMESTEPS}")
    
    # Call the new function
    create_enhanced_animation(history)
    
    print("--- Simulation Finished ---")

if __name__ == "__main__":
    run()