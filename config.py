# config.py - REVISED & STABLE

# -- Lattice Parameters --
N = 100

# -- Simulation Time --
TIMESTEPS = 300
DT = 0.02  # CRITICAL FIX: Reduced from 0.1 to 0.02 for stability

# -- Model Physics Parameters --
ALPHA = 0.5  # Reduced from 0.8 to make the system less "stiff"
XI = 8.0     
GAMMA = 0.01 # Reduced gamma slightly for a clearer visual

# -- Initial Conditions --
INITIAL_SITE_1 = N // 8
INITIAL_SITE_2 = N // 4