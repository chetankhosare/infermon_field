# visualization.py
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import config

def create_enhanced_animation(history):
    """
    Generates an advanced animation with a 2D heatmap and a 1D cross-section.
    """
    print("Creating enhanced animation...")
    
    # --- Setup the Figure and Subplots ---
    fig, (ax1, ax2) = plt.subplots(
        2, 1, 
        figsize=(8, 10), 
        gridspec_kw={'height_ratios': [4, 1.5]} # Make the top plot bigger
    )
    fig.suptitle("Infermon Correlation Dynamics", fontsize=16)

    # Find global min/max for a stable color scale
    vmax = np.max(history)
    vmin = -vmax # Symmetrize for the 'RdBu_r' colormap
    
    # --- Plot 1: The 2D Correlation Heatmap ---
    # Using 'plasma' for a more vibrant look. 'RdBu_r' is also great.
    img = ax1.imshow(history[0], cmap='plasma', vmin=vmin, vmax=vmax, origin='lower',
                     extent=[0, config.N, 0, config.N], interpolation='bicubic')
    
    cbar = fig.colorbar(img, ax=ax1, label='Correlation Strength C_jk', pad=0.02)
    ax1.set_xlabel("Lattice Site 'k'")
    ax1.set_ylabel("Lattice Site 'j'")
    ax1.set_title("2D Correlation Matrix C(j,k)")
    
    # Add a marker for the initial correlation point for reference
    cross_section_line_pos = config.INITIAL_SITE_2
    ax1.axhline(y=cross_section_line_pos, color='cyan', linestyle='--', lw=1.5, label=f'Slice at j={cross_section_line_pos}')
    ax1.legend(loc='upper right')

    # --- Plot 2: The 1D Cross-Section ---
    # This plot shows C(j, k) for a fixed j, showing how one point correlates with all others.
    line, = ax2.plot(history[0][cross_section_line_pos, :], color='cyan')
    ax2.set_xlim(0, config.N)
    ax2.set_ylim(vmin * 1.1, vmax * 1.1)
    ax2.set_xlabel("Lattice Site 'k'")
    ax2.set_ylabel("Correlation")
    ax2.set_title(f"1D Cross-Section at j = {cross_section_line_pos}")
    ax2.grid(True, linestyle=':', alpha=0.6)

    # Dynamic time text
    time_text = fig.text(0.5, 0.95, '', ha='center', va='bottom', fontsize=12)

    # Adjust layout to prevent titles from overlapping
    fig.tight_layout(rect=[0, 0.03, 1, 0.93])

    # --- Animation Function ---
    def update(frame):
        # Update the 2D heatmap data
        img.set_data(history[frame])
        
        # Update the 1D line plot data
        line.set_ydata(history[frame][cross_section_line_pos, :])
        
        # Update the time text
        current_time = frame * config.DT
        time_text.set_text(f'Time = {current_time:.1f} | Frame: {frame}/{len(history)}')
        
        return [img, line, time_text]

    # --- Create and Save Animation ---
    ani = animation.FuncAnimation(fig, update, frames=len(history), blit=True, interval=40)
    
    output_filename = 'infermon_simulation_enhanced.gif'
    # Increase DPI for a much higher quality GIF
    ani.save(output_filename, writer='pillow', dpi=150)
    print(f"Enhanced animation saved as {output_filename}")
    plt.close()