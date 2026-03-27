import math
import numpy as np
import matplotlib.pyplot as plt
from typing import Optional
from .models import Point

class AlgebraVisualizer:
    def __init__(self, style: str = 'dark_background'):
        plt.style.use(style)

    def _setup_plot(self, title: str) -> None:
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        self.ax.set_title(title, fontsize=14, pad=20)
        self.ax.grid(True, linestyle='--', alpha=0.3)
        self.ax.axhline(0, color='gray', linewidth=0.5)
        self.ax.axvline(0, color='gray', linewidth=0.5)

    def _finalize_plot(self, save_path: Optional[str]) -> None:
        self.ax.legend(loc="best")
        if save_path:
            plt.savefig(save_path, bbox_inches='tight', dpi=300)
        else:
            plt.show()
        plt.close(self.fig)

    def draw_line(self, origin: Point, recovery_point: Point, title: str = "Cypherpunk Line Wallet", save_path: Optional[str] = None) -> None:
        self._setup_plot(title)
        
        dx = recovery_point.x - origin.x
        dy = recovery_point.y - origin.y
        slope = dy / dx if dx != 0 else 0
        
        padding = abs(dx) * 0.2
        x_vals = np.linspace(origin.x - padding, recovery_point.x + padding, 500)
        y_vals = slope * (x_vals - origin.x) + origin.y
        
        self.ax.plot(x_vals, y_vals, color='#00ff00', alpha=0.7, label="Cryptographic Path")
        self.ax.scatter([origin.x], [origin.y], color='#3498db', s=100, zorder=5, label=f"Mental Origin {origin.x, origin.y}")
        self.ax.scatter([recovery_point.x], [recovery_point.y], color='#e74c3c', s=100, zorder=5, label=f"Recovery Point {recovery_point.x, recovery_point.y}")
        
        self._finalize_plot(save_path)

    def draw_circle(self, center: Point, recovery_point: Point, title: str = "Cypherpunk Circle Wallet", save_path: Optional[str] = None) -> None:
        self._setup_plot(title)
        
        r_squared = (recovery_point.x - center.x)**2 + (recovery_point.y - center.y)**2
        radius = math.isqrt(r_squared)
        
        circle = plt.Circle((center.x, center.y), radius, color='#00ff00', fill=False, alpha=0.7, label="Cryptographic Boundary")
        self.ax.add_patch(circle)
        
        self.ax.scatter([center.x], [center.y], color='#3498db', s=100, zorder=5, label=f"Mental Center {center.x, center.y}")
        self.ax.scatter([recovery_point.x], [recovery_point.y], color='#e74c3c', s=100, zorder=5, label=f"Recovery Point {recovery_point.x, recovery_point.y}")
        
        padding = radius * 1.5
        self.ax.set_xlim(center.x - padding, center.x + padding)
        self.ax.set_ylim(center.y - padding, center.y + padding)
        self.ax.set_aspect('equal', adjustable='datalim')
        
        self._finalize_plot(save_path)

    def draw_parabola(self, vertex: Point, recovery_point: Point, title: str = "Cypherpunk Parabola Wallet", save_path: Optional[str] = None) -> None:
        self._setup_plot(title)
        
        dx = recovery_point.x - vertex.x
        dy = recovery_point.y - vertex.y
        a = dy / (dx**2) if dx != 0 else 0
        
        padding = abs(dx) * 0.5
        x_vals = np.linspace(vertex.x - padding, recovery_point.x + padding, 500)
        y_vals = a * (x_vals - vertex.x)**2 + vertex.y
        
        self.ax.plot(x_vals, y_vals, color='#00ff00', alpha=0.7, label="Cryptographic Curve")
        self.ax.scatter([vertex.x], [vertex.y], color='#3498db', s=100, zorder=5, label=f"Mental Vertex {vertex.x, vertex.y}")
        self.ax.scatter([recovery_point.x], [recovery_point.y], color='#e74c3c', s=100, zorder=5, label=f"Recovery Point {recovery_point.x, recovery_point.y}")
        
        self._finalize_plot(save_path)