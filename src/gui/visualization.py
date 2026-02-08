"""
FNM-509 Advanced Visualization Components
==========================================
Real-time encryption visualization, waveform analyzers, and 3D effects.
"""

import tkinter as tk
from tkinter import Canvas
import math
import random
from typing import List, Tuple
import colorsys


class WaveformAnalyzer(Canvas):
    """
    Real-time waveform visualization for polynomial coefficients.
    Displays encryption/decryption activity as animated waveforms.
    """
    
    def __init__(self, parent, width=600, height=150, **kwargs):
        super().__init__(parent, width=width, height=height,
                         bg="#0a0e27", highlightthickness=0, **kwargs)
        self.width = width
        self.height = height
        self.data_points = []
        self.max_points = 200
        self.animation_phase = 0
        self.is_animating = False
        
    def set_data(self, coefficients: List[int]):
        """Set coefficient data for visualization."""
        # Normalize and sample data
        if len(coefficients) > self.max_points:
            step = len(coefficients) // self.max_points
            self.data_points = coefficients[::step][:self.max_points]
        else:
            self.data_points = coefficients + [0] * (self.max_points - len(coefficients))
        
        self.draw()
    
    def draw(self):
        """Draw the waveform."""
        self.delete("all")
        
        if not self.data_points:
            # Draw idle state
            self.draw_idle_wave()
            return
        
        # Calculate scaling
        max_val = max(abs(v) for v in self.data_points) or 1
        scale = (self.height / 2 - 20) / max_val
        
        # Draw grid
        self.draw_grid()
        
        # Draw waveform
        points = []
        for i, val in enumerate(self.data_points):
            x = (i / len(self.data_points)) * self.width
            y = (self.height / 2) - (val * scale)
            points.append((x, y))
        
        # Draw gradient line
        for i in range(len(points) - 1):
            x1, y1 = points[i]
            x2, y2 = points[i + 1]
            
            # Color gradient based on position
            hue = i / len(points)
            r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 1.0)
            color = f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"
            
            self.create_line(x1, y1, x2, y2, fill=color, width=2, smooth=True)
        
        # Draw glow effect
        for i in range(len(points) - 1):
            x1, y1 = points[i]
            x2, y2 = points[i + 1]
            self.create_line(x1, y1, x2, y2, fill="#00ff88", width=1, 
                           smooth=True, stipple="gray50")
    
    def draw_grid(self):
        """Draw background grid."""
        # Horizontal lines
        for i in range(5):
            y = (i / 4) * self.height
            self.create_line(0, y, self.width, y, fill="#1a2332", width=1)
        
        # Vertical lines
        for i in range(10):
            x = (i / 9) * self.width
            self.create_line(x, 0, x, self.height, fill="#1a2332", width=1)
        
        # Center line
        self.create_line(0, self.height/2, self.width, self.height/2, 
                        fill="#00d4ff", width=1, dash=(5, 5))
    
    def draw_idle_wave(self):
        """Draw animated idle waveform."""
        self.draw_grid()
        
        points = []
        for i in range(self.max_points):
            x = (i / self.max_points) * self.width
            # Sine wave with phase offset
            y = self.height/2 + 20 * math.sin(i * 0.1 + self.animation_phase)
            points.append((x, y))
        
        for i in range(len(points) - 1):
            x1, y1 = points[i]
            x2, y2 = points[i + 1]
            self.create_line(x1, y1, x2, y2, fill="#00d4ff", width=2, smooth=True)
        
        self.animation_phase += 0.1
    
    def animate_idle(self):
        """Animate idle state."""
        if self.is_animating:
            self.draw_idle_wave()
            self.after(50, self.animate_idle)
    
    def start_idle_animation(self):
        """Start idle animation."""
        self.is_animating = True
        self.animate_idle()
    
    def stop_idle_animation(self):
        """Stop idle animation."""
        self.is_animating = False


class PolynomialRing3D(Canvas):
    """
    3D visualization of polynomial ring structure.
    Displays rotating ring topology with coefficient distribution.
    """
    
    def __init__(self, parent, width=400, height=400, **kwargs):
        super().__init__(parent, width=width, height=height,
                         bg="#0a0e27", highlightthickness=0, **kwargs)
        self.width = width
        self.height = height
        self.rotation_x = 0
        self.rotation_y = 0
        self.rotation_z = 0
        self.auto_rotate = True
        self.coefficients = []
        
    def set_polynomial(self, coeffs: List[int]):
        """Set polynomial coefficients to visualize."""
        self.coefficients = coeffs
        self.draw()
    
    def draw(self):
        """Draw 3D ring structure."""
        self.delete("all")
        
        center_x = self.width / 2
        center_y = self.height / 2
        
        if not self.coefficients:
            # Draw empty ring
            self.draw_empty_ring(center_x, center_y)
            return
        
        # Ring parameters
        major_radius = 120
        minor_radius = 30
        num_points = len(self.coefficients)
        
        # Generate 3D torus points
        points_3d = []
        for i, coeff in enumerate(self.coefficients):
            # Parametric torus equations
            u = (i / num_points) * 2 * math.pi
            v = (abs(coeff) / 10) * 2 * math.pi  # Vary minor angle by coefficient
            
            # 3D coordinates
            x = (major_radius + minor_radius * math.cos(v)) * math.cos(u)
            y = (major_radius + minor_radius * math.cos(v)) * math.sin(u)
            z = minor_radius * math.sin(v)
            
            # Apply rotations
            x, y, z = self.rotate_3d(x, y, z)
            
            points_3d.append((x, y, z, coeff))
        
        # Sort by z-depth for painter's algorithm
        points_3d.sort(key=lambda p: p[2])
        
        # Draw points
        for x, y, z, coeff in points_3d:
            # Project to 2D
            scale = 200 / (200 + z)
            screen_x = center_x + x * scale
            screen_y = center_y + y * scale
            
            # Size and color based on coefficient value
            size = 3 + abs(coeff) * 0.5
            intensity = int(100 + (z + minor_radius) / (2 * minor_radius) * 155)
            
            if coeff > 0:
                color = f"#{intensity:02x}{255:02x}{intensity:02x}"  # Green
            elif coeff < 0:
                color = f"#{255:02x}{intensity:02x}{intensity:02x}"  # Red
            else:
                color = f"#{intensity:02x}{intensity:02x}{255:02x}"  # Blue
            
            self.create_oval(
                screen_x - size, screen_y - size,
                screen_x + size, screen_y + size,
                fill=color, outline=""
            )
        
        # Update rotation
        if self.auto_rotate:
            self.rotation_y += 0.02
            self.rotation_x += 0.01
    
    def rotate_3d(self, x, y, z):
        """Apply 3D rotation transformations."""
        # Rotate around Y axis
        cos_y = math.cos(self.rotation_y)
        sin_y = math.sin(self.rotation_y)
        new_x = x * cos_y - z * sin_y
        new_z = x * sin_y + z * cos_y
        x, z = new_x, new_z
        
        # Rotate around X axis
        cos_x = math.cos(self.rotation_x)
        sin_x = math.sin(self.rotation_x)
        new_y = y * cos_x - z * sin_x
        new_z = y * sin_x + z * cos_x
        y, z = new_y, new_z
        
        return x, y, z
    
    def draw_empty_ring(self, center_x, center_y):
        """Draw wireframe ring when no data."""
        radius = 120
        num_segments = 60
        
        for i in range(num_segments):
            angle1 = (i / num_segments) * 2 * math.pi
            angle2 = ((i + 1) / num_segments) * 2 * math.pi
            
            x1 = center_x + radius * math.cos(angle1 + self.rotation_y)
            y1 = center_y + radius * math.sin(angle1 + self.rotation_y) * 0.5
            x2 = center_x + radius * math.cos(angle2 + self.rotation_y)
            y2 = center_y + radius * math.sin(angle2 + self.rotation_y) * 0.5
            
            self.create_line(x1, y1, x2, y2, fill="#00d4ff", width=2)
        
        self.rotation_y += 0.02
    
    def animate(self):
        """Animation loop."""
        self.draw()
        if self.auto_rotate:
            self.after(33, self.animate)


class EncryptionFlowDiagram(Canvas):
    """
    Visual flow diagram showing encryption/decryption process.
    """
    
    def __init__(self, parent, width=700, height=300, **kwargs):
        super().__init__(parent, width=width, height=height,
                         bg="#0a0e27", highlightthickness=0, **kwargs)
        self.width = width
        self.height = height
        self.current_stage = 0
        self.stages = [
            "Plaintext Input",
            "UTF-8 Encoding",
            "Block Segmentation",
            "Polynomial Mapping",
            "NTRU Encryption",
            "Ciphertext Output"
        ]
    
    def draw_flow(self, active_stage=None):
        """Draw the encryption flow diagram."""
        self.delete("all")
        
        if active_stage is not None:
            self.current_stage = active_stage
        
        # Calculate positions
        num_stages = len(self.stages)
        stage_width = self.width / (num_stages + 1)
        y_center = self.height / 2
        
        for i, stage_name in enumerate(self.stages):
            x = stage_width * (i + 1)
            
            # Determine if stage is active
            is_active = i <= self.current_stage
            is_current = i == self.current_stage
            
            # Box colors
            if is_current:
                box_color = "#00ff88"
                text_color = "#000000"
                border_width = 3
            elif is_active:
                box_color = "#00d4ff"
                text_color = "#000000"
                border_width = 2
            else:
                box_color = "#1a3d5c"
                text_color = "#666666"
                border_width = 1
            
            # Draw stage box
            box_width = 100
            box_height = 60
            self.create_rectangle(
                x - box_width/2, y_center - box_height/2,
                x + box_width/2, y_center + box_height/2,
                fill=box_color, outline="#ffffff", width=border_width
            )
            
            # Draw stage label
            self.create_text(
                x, y_center,
                text=stage_name, fill=text_color,
                font=("Segoe UI", 8, "bold"), width=box_width-10
            )
            
            # Draw arrow to next stage
            if i < num_stages - 1:
                arrow_x1 = x + box_width/2
                arrow_x2 = x + stage_width - box_width/2
                arrow_color = "#00ff88" if is_active else "#333333"
                
                self.create_line(
                    arrow_x1, y_center, arrow_x2, y_center,
                    fill=arrow_color, width=2, arrow=tk.LAST
                )
    
    def animate_flow(self):
        """Animate through all stages."""
        if self.current_stage < len(self.stages) - 1:
            self.current_stage += 1
            self.draw_flow()
            self.after(500, self.animate_flow)
        else:
            self.current_stage = 0
    
    def reset(self):
        """Reset to initial state."""
        self.current_stage = 0
        self.draw_flow()


class SecurityMeter(Canvas):
    """
    Animated security strength meter.
    """
    
    def __init__(self, parent, width=300, height=150, **kwargs):
        super().__init__(parent, width=width, height=height,
                         bg="#0a0e27", highlightthickness=0, **kwargs)
        self.width = width
        self.height = height
        self.security_level = 0  # 0-100
        self.target_level = 0
        
    def set_security_level(self, level: int):
        """Set target security level (0-100)."""
        self.target_level = max(0, min(100, level))
        self.animate_to_target()
    
    def animate_to_target(self):
        """Animate meter to target value."""
        if abs(self.security_level - self.target_level) > 1:
            # Smooth approach
            self.security_level += (self.target_level - self.security_level) * 0.1
            self.draw()
            self.after(30, self.animate_to_target)
        else:
            self.security_level = self.target_level
            self.draw()
    
    def draw(self):
        """Draw the security meter."""
        self.delete("all")
        
        # Title
        self.create_text(
            self.width / 2, 20,
            text="SECURITY STRENGTH", fill="#ffffff",
            font=("Segoe UI", 12, "bold")
        )
        
        # Meter bar
        bar_width = self.width - 40
        bar_height = 40
        bar_x = 20
        bar_y = 50
        
        # Background
        self.create_rectangle(
            bar_x, bar_y, bar_x + bar_width, bar_y + bar_height,
            fill="#1a1e3a", outline="#00d4ff", width=2
        )
        
        # Fill level
        fill_width = (self.security_level / 100) * bar_width
        
        # Color gradient based on level
        if self.security_level < 30:
            fill_color = "#ff6b6b"
            label = "WEAK"
        elif self.security_level < 70:
            fill_color = "#ffaa00"
            label = "MODERATE"
        else:
            fill_color = "#00ff88"
            label = "STRONG"
        
        self.create_rectangle(
            bar_x, bar_y, bar_x + fill_width, bar_y + bar_height,
            fill=fill_color, outline=""
        )
        
        # Percentage text
        self.create_text(
            self.width / 2, bar_y + bar_height / 2,
            text=f"{int(self.security_level)}%", fill="#ffffff",
            font=("Segoe UI", 14, "bold")
        )
        
        # Status label
        self.create_text(
            self.width / 2, bar_y + bar_height + 25,
            text=label, fill=fill_color,
            font=("Segoe UI", 16, "bold")
        )


class ParticleSystem:
    """
    Advanced particle system for visual effects.
    """
    
    def __init__(self, canvas: Canvas):
        self.canvas = canvas
        self.particles = []
    
    def emit(self, x, y, count=30, speed_range=(2, 8), color_palette=None):
        """Emit particles from a point."""
        if color_palette is None:
            color_palette = ["#00ff88", "#00d4ff", "#ff00ff", "#ffaa00"]
        
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(*speed_range)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            color = random.choice(color_palette)
            size = random.randint(2, 6)
            lifetime = random.randint(30, 60)
            
            self.particles.append({
                'x': x, 'y': y, 'vx': vx, 'vy': vy,
                'color': color, 'size': size,
                'lifetime': lifetime, 'max_lifetime': lifetime,
                'id': None
            })
    
    def update(self):
        """Update all particles."""
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        
        active_particles = []
        
        for particle in self.particles:
            # Update position
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            
            # Apply gravity
            particle['vy'] += 0.2
            
            # Friction
            particle['vx'] *= 0.98
            particle['vy'] *= 0.98
            
            # Decrease lifetime
            particle['lifetime'] -= 1
            
            # Calculate alpha
            alpha = particle['lifetime'] / particle['max_lifetime']
            
            # Remove old particle drawing
            if particle['id']:
                self.canvas.delete(particle['id'])
            
            # Draw if still alive
            if particle['lifetime'] > 0:
                size = particle['size'] * alpha
                particle['id'] = self.canvas.create_oval(
                    particle['x'] - size, particle['y'] - size,
                    particle['x'] + size, particle['y'] + size,
                    fill=particle['color'], outline=""
                )
                active_particles.append(particle)
        
        self.particles = active_particles
    
    def clear(self):
        """Remove all particles."""
        for particle in self.particles:
            if particle['id']:
                self.canvas.delete(particle['id'])
        self.particles = []
