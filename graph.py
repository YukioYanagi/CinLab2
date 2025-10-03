import matplotlib.pyplot as plt
import numpy as np

def plot_basic_parabola():
    x = np.linspace(-10, 10, 400)
    y = x ** 2
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='y = x²')
    
    plt.title('График функции y = x²', fontsize=14, fontweight='bold')
    plt.xlabel('x', fontsize=12)
    plt.ylabel('y', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_basic_parabola()