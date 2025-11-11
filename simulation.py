# simulation.py
import numpy as np
import config

def create_exponential_kernel():
    """
    Pre-computes the 4D exponential-decay kernel tensor K_jk,pq. [cite: 105]
    This is the engine of the non-local correlation spread.
    """
    print("Building 4D kernel... this may take a moment.")
    # Create index arrays for j, k, p, q
    j, k, p, q = np.meshgrid(
        np.arange(config.N),
        np.arange(config.N),
        np.arange(config.N),
        np.arange(config.N),
        indexing='ij'
    )
    
    # Calculate the kernel based on the formula in the paper [cite: 105]
    distance = np.abs(j - p) + np.abs(k - q)
    kernel = (config.ALPHA / config.N) * np.exp(-distance / config.XI)
    print("Kernel built successfully.")
    return kernel

class InfermonSimulator:
    def __init__(self):
        # The correlation matrix C_jk(t) [cite: 153]
        self.C = np.zeros((config.N, config.N), dtype=float)
        
        # Inject the initial correlation "manually"
        # This acts as our driving source F_jk [cite: 69]
        self.C[config.INITIAL_SITE_1, config.INITIAL_SITE_2] = 1.0
        self.C[config.INITIAL_SITE_2, config.INITIAL_SITE_1] = 1.0 # Symmetric
        
        # Pre-compute the kernel for efficiency
        self.K = create_exponential_kernel()

    def step(self):
        """
        Executes one time-step of the simulation using Eq. (7). [cite: 99]
        """
        # This is the core calculation from the paper's pseudo-code [cite: 150, 166]
        # np.einsum is a very fast way to do the sum over p and q
        sum_term = np.einsum('jkpq,pq->jk', self.K, self.C)
        
        # Calculate the change in C (C_dot) [cite: 167]
        c_dot = sum_term - config.GAMMA * self.C
        
        # Update C using the simple Euler method
        self.C += c_dot * config.DT