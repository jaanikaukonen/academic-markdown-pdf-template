import matplotlib.pyplot as plt
import numpy as np
import os
from matplotlib.patches import FancyBboxPatch

# Ensure figs directory exists
os.makedirs("figs", exist_ok=True)

# Set consistent style for all plots
plt.style.use('default')
plt.rcParams.update({
    'font.size': 12,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'xtick.labelsize': 11,
    'ytick.labelsize': 11,
    'legend.fontsize': 11,
    'figure.titlesize': 16
})

# 1. Example Plot (analytical data)
def create_example_plot():
    x = np.linspace(0, 10, 200)
    y1 = np.sin(x) * np.exp(-x/5)
    y2 = np.cos(x) * np.exp(-x/7)
    
    plt.figure(figsize=(8, 6))
    plt.plot(x, y1, 'b-', linewidth=2, label='Compound A')
    plt.plot(x, y2, 'r--', linewidth=2, label='Compound B')
    plt.title("UV-Vis Absorption Spectra")
    plt.xlabel("Wavelength (nm)")
    plt.ylabel("Absorbance")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("figs/example_plot.pdf", bbox_inches='tight')
    plt.close()

# 2. Reaction Scheme (simplified)
def create_reaction_scheme():
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Hide axes
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # Starting material
    rect1 = FancyBboxPatch((0.5, 2.5), 2, 1, 
                           boxstyle="round,pad=0.1", 
                           facecolor='lightblue', 
                           edgecolor='black')
    ax.add_patch(rect1)
    ax.text(1.5, 3, 'Starting\nMaterial', ha='center', va='center', fontweight='bold')
    
    # Arrow
    ax.arrow(3, 3, 1.5, 0, head_width=0.2, head_length=0.2, fc='black', ec='black')
    ax.text(3.75, 3.5, 'Reagent X\n80°C, 2h', ha='center', va='bottom', fontsize=10)
    
    # Product
    rect2 = FancyBboxPatch((5, 2.5), 2, 1, 
                           boxstyle="round,pad=0.1", 
                           facecolor='lightgreen', 
                           edgecolor='black')
    ax.add_patch(rect2)
    ax.text(6, 3, 'Product\n85% yield', ha='center', va='center', fontweight='bold')
    
    # Conditions
    ax.text(3.75, 1.5, 'Conditions: Solvent Y, N₂ atmosphere', ha='center', va='center', 
            fontsize=10, style='italic')
    
    plt.title("General Reaction Scheme", fontsize=16, pad=20)
    plt.tight_layout()
    plt.savefig("figs/reaction_scheme.pdf", bbox_inches='tight')
    plt.close()

# 3. 1H NMR Spectrum (simulated)
def create_nmr_spectrum():
    # Simulated NMR data
    ppm = np.linspace(0, 10, 1000)
    
    # Create baseline
    spectrum = np.zeros_like(ppm)
    
    # Add peaks (chemical shifts for typical organic compound)
    peaks = [
        (7.3, 0.8, 0.1),
        (7.1, 0.6, 0.1),
        (4.2, 0.4, 0.05),
        (2.8, 0.3, 0.08),
        (1.3, 1.0, 0.06),
    ]
    
    for shift, height, width in peaks:
        spectrum += height * np.exp(-((ppm - shift) / width)**2)
    
    plt.figure(figsize=(10, 6))
    plt.plot(ppm, spectrum, 'k-', linewidth=1)
    plt.xlabel('Chemical Shift (ppm)')
    plt.ylabel('Intensity')
    plt.title('¹H NMR Spectrum (400 MHz, CDCl₃)')
    plt.xlim(10, 0)
    plt.ylim(-0.1, 1.1)
    plt.grid(True, alpha=0.3)
    
    plt.text(7.2, 0.9, '5H', ha='center', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor='white'))
    plt.text(4.2, 0.5, '2H', ha='center', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor='white'))
    plt.text(2.8, 0.4, '2H', ha='center', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor='white'))
    plt.text(1.3, 1.1, '3H', ha='center', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor='white'))
    
    plt.tight_layout()
    plt.savefig("figs/nmr_1H.pdf", bbox_inches='tight')
    plt.close()

# 4. Additional Plot (kinetics data)
def create_additional_plot():
    # Simulated kinetics data
    time = np.linspace(0, 100, 50)
    
    # First order kinetics for different temperatures
    k1 = 0.05
    k2 = 0.08
    k3 = 0.12
    
    conc1 = np.exp(-k1 * time)
    conc2 = np.exp(-k2 * time)
    conc3 = np.exp(-k3 * time)
    
    plt.figure(figsize=(8, 6))
    plt.semilogy(time, conc1, 'bo-', label='25°C', markersize=4)
    plt.semilogy(time, conc2, 'rs-', label='35°C', markersize=4)
    plt.semilogy(time, conc3, 'g^-', label='45°C', markersize=4)
    
    plt.xlabel('Time (min)')
    plt.ylabel('Concentration (M)')
    plt.title('Temperature-Dependent Reaction Kinetics')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.ylim(0.01, 1)
    plt.tight_layout()
    plt.savefig("figs/additional_plot.pdf", bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    print("Generating chemistry paper figures...")
    
    create_example_plot()
    print("✓ Created example_plot.pdf (UV-Vis spectra)")
    
    create_reaction_scheme()
    print("✓ Created reaction_scheme.pdf (reaction scheme)")
    
    create_nmr_spectrum()
    print("✓ Created nmr_1H.pdf (1H NMR spectrum)")
    
    create_additional_plot()
    print("✓ Created additional_plot.pdf (kinetics data)")
    
    print("\nAll figures saved to figs/ directory")