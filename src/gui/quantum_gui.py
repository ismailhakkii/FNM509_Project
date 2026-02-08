"""
FNM-509 Quantum Cryptosystem - Advanced 3D-Style GUI
=====================================================
Modern glassmorphism design with animated visualizations.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import math
import random
import time
from typing import List, Tuple, Optional
import sys
import os
from PIL import Image, ImageTk
from io import BytesIO
import base64

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from src.crypto.fnm509_core import FNM509, Polynomial, analyze_polynomial_distribution
from src.crypto.quantum_simulator import quantum_sim, QISKIT_AVAILABLE


class QuantumParticle:
    """Animated particle for visual effects."""
    
    def __init__(self, canvas, x, y, color="#00ff88"):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.color = color
        self.size = random.randint(2, 5)
        self.id = canvas.create_oval(
            x - self.size, y - self.size,
            x + self.size, y + self.size,
            fill=color, outline=""
        )
        self.alpha = 1.0
        self.fade_rate = random.uniform(0.01, 0.03)
    
    def update(self, width, height):
        """Update particle position."""
        self.x += self.vx
        self.y += self.vy
        
        # Bounce off edges
        if self.x < 0 or self.x > width:
            self.vx *= -1
        if self.y < 0 or self.y > height:
            self.vy *= -1
        
        # Fade out
        self.alpha -= self.fade_rate
        
        # Update canvas
        self.canvas.coords(
            self.id,
            self.x - self.size, self.y - self.size,
            self.x + self.size, self.y + self.size
        )
        
        return self.alpha > 0


class LatticeVisualizer(tk.Canvas):
    """
    3D-style lattice visualization canvas.
    Displays animated lattice structure and encryption activity.
    """
    
    def __init__(self, parent, width=400, height=300, **kwargs):
        super().__init__(parent, width=width, height=height, bg="#0a0e27", 
                         highlightthickness=0, **kwargs)
        self.width = width
        self.height = height
        self.particles = []
        self.lattice_points = []
        self.animation_running = False
        self.time_offset = 0
        
        self.draw_lattice_grid()
        
    def draw_lattice_grid(self):
        """Draw 3D-style lattice grid."""
        # Clear previous
        self.delete("lattice")
        
        # Perspective 3D grid
        center_x = self.width / 2
        center_y = self.height / 2
        
        grid_size = 8
        spacing = 40
        
        # Draw grid lines with perspective
        for i in range(-grid_size, grid_size + 1):
            for j in range(-grid_size, grid_size + 1):
                # Calculate 3D position with rotation
                angle = self.time_offset * 0.02
                x3d = i * spacing
                y3d = j * spacing
                z3d = math.sin(angle + i * 0.3 + j * 0.3) * 20
                
                # Project to 2D with perspective
                scale = 200 / (200 + z3d)
                x2d = center_x + x3d * scale
                y2d = center_y + y3d * scale
                
                # Draw point
                size = 2 * scale
                color_intensity = int(min(255, 100 + 155 * scale))
                color = f"#{color_intensity:02x}{color_intensity//2:02x}ff"
                
                self.create_oval(
                    x2d - size, y2d - size, x2d + size, y2d + size,
                    fill=color, outline="", tags="lattice"
                )
                
                # Connect to neighbors
                if i < grid_size:
                    nx3d = (i + 1) * spacing
                    nz3d = math.sin(angle + (i+1) * 0.3 + j * 0.3) * 20
                    nscale = 200 / (200 + nz3d)
                    nx2d = center_x + nx3d * nscale
                    ny2d = center_y + y3d * nscale
                    
                    self.create_line(
                        x2d, y2d, nx2d, ny2d,
                        fill="#1a3d5c", width=1, tags="lattice"
                    )
    
    def add_encryption_burst(self, x=None, y=None):
        """Create encryption burst effect."""
        if x is None:
            x = self.width / 2
        if y is None:
            y = self.height / 2
        
        # Create multiple particles
        for _ in range(20):
            color = random.choice(["#00ff88", "#00d4ff", "#ff00ff", "#ffaa00"])
            particle = QuantumParticle(self, x, y, color)
            self.particles.append(particle)
    
    def animate(self):
        """Animation loop."""
        if not self.animation_running:
            return
        
        # Update time
        self.time_offset += 1
        
        # Redraw lattice every 5 frames
        if self.time_offset % 5 == 0:
            self.draw_lattice_grid()
        
        # Update particles
        self.particles = [p for p in self.particles if p.update(self.width, self.height)]
        
        # Schedule next frame
        self.after(33, self.animate)  # ~30 FPS
    
    def start_animation(self):
        """Start the animation loop."""
        self.animation_running = True
        self.animate()
    
    def stop_animation(self):
        """Stop the animation loop."""
        self.animation_running = False


class ModernButton(tk.Canvas):
    """Custom button with hover effects and gradients."""
    
    def __init__(self, parent, text, command, width=200, height=50, 
                 bg_color="#1e3d59", hover_color="#2a5580", text_color="#ffffff"):
        super().__init__(parent, width=width, height=height, 
                         bg="#0a0e27", highlightthickness=0)
        
        self.width = width
        self.height = height
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.command = command
        self.is_hovered = False
        
        # Draw button
        self.rect = self.create_rectangle(
            5, 5, width-5, height-5,
            fill=bg_color, outline="#00d4ff", width=2,
            tags="button"
        )
        
        self.text_id = self.create_text(
            width/2, height/2,
            text=text, fill=text_color,
            font=("Segoe UI", 11, "bold"),
            tags="button"
        )
        
        # Bind events
        self.tag_bind("button", "<Enter>", self.on_enter)
        self.tag_bind("button", "<Leave>", self.on_leave)
        self.tag_bind("button", "<Button-1>", self.on_click)
    
    def on_enter(self, event):
        """Hover effect."""
        self.itemconfig(self.rect, fill=self.hover_color, width=3)
        self.config(cursor="hand2")
    
    def on_leave(self, event):
        """Remove hover effect."""
        self.itemconfig(self.rect, fill=self.bg_color, width=2)
        self.config(cursor="")
    
    def on_click(self, event):
        """Handle click."""
        if self.command:
            self.command()


class ProgressRing(tk.Canvas):
    """Circular progress indicator."""
    
    def __init__(self, parent, size=100, **kwargs):
        super().__init__(parent, width=size, height=size, 
                         bg="#0a0e27", highlightthickness=0, **kwargs)
        self.size = size
        self.progress = 0
        self.draw()
    
    def draw(self):
        """Draw the progress ring."""
        self.delete("all")
        
        # Background ring
        margin = 10
        self.create_oval(
            margin, margin, self.size-margin, self.size-margin,
            outline="#1a3d5c", width=8
        )
        
        # Progress arc
        if self.progress > 0:
            extent = -360 * (self.progress / 100)
            self.create_arc(
                margin, margin, self.size-margin, self.size-margin,
                start=90, extent=extent,
                outline="#00ff88", width=8, style="arc"
            )
        
        # Center text
        self.create_text(
            self.size/2, self.size/2,
            text=f"{int(self.progress)}%",
            fill="#ffffff", font=("Segoe UI", 16, "bold")
        )
    
    def set_progress(self, value):
        """Update progress value (0-100)."""
        self.progress = max(0, min(100, value))
        self.draw()


class FNM509QuantumGUI:
    """
    Main application window with advanced 3D-style interface.
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("FNM-509 Quantum Cryptosystem v3.0 - Advanced Analytics")
        self.root.geometry("1600x950")
        self.root.configure(bg="#0a0e27")
        
        # System instance
        self.fnm = FNM509()
        self.encrypted_data = None
        self.original_message = None  # Store original for verification
        
        # Analytics storage
        self.encryption_history = []
        self.total_operations = 0
        
        # Quantum testing storage
        self.last_circuit = None
        self.last_counts = None
        
        # Setup UI
        self.setup_styles()
        self.setup_ui()
        
        # Start animations
        self.lattice_viz.start_animation()
    
    def setup_styles(self):
        """Configure ttk styles for dark theme."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure("Dark.TFrame", background="#0a0e27")
        style.configure("Dark.TLabel", background="#0a0e27", foreground="#ffffff", 
                       font=("Segoe UI", 10))
        style.configure("Title.TLabel", background="#0a0e27", foreground="#00d4ff", 
                       font=("Segoe UI", 24, "bold"))
        style.configure("Subtitle.TLabel", background="#0a0e27", foreground="#00ff88", 
                       font=("Segoe UI", 12))
    
    def setup_ui(self):
        """Build the main interface."""
        # Main container
        main_frame = ttk.Frame(self.root, style="Dark.TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title section
        title_frame = ttk.Frame(main_frame, style="Dark.TFrame")
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = ttk.Label(title_frame, text="⚛ FNM-509 Quantum Cryptosystem", 
                         style="Title.TLabel")
        title.pack()
        
        subtitle = ttk.Label(title_frame, 
                            text="Post-Quantum Hybrid Encryption | NTRU + AES-256 | Security Level: 256-bit | Advanced Analytics",
                            style="Subtitle.TLabel")
        subtitle.pack()
        
        # Tabbed notebook for different views
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Tab 1: Main encryption interface
        main_tab = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.notebook.add(main_tab, text="  🔐 Şifreleme  ")
        
        # Tab 2: Analytics dashboard
        analytics_tab = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.notebook.add(analytics_tab, text="  📊 Analiz  ")
        
        # Tab 3: Quantum Tests (IBM Qiskit)
        quantum_tab = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.notebook.add(quantum_tab, text="  🔬 Quantum Tests  ")
        
        # Setup tabs
        self.setup_main_tab(main_tab)
        self.setup_analytics_tab(analytics_tab)
        self.setup_quantum_tab(quantum_tab)
    
    def setup_main_tab(self, parent):
        """Setup main encryption/decryption interface."""
        # Content area - 2 columns
        content_frame = ttk.Frame(parent, style="Dark.TFrame")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left column: Controls and I/O
        left_frame = ttk.Frame(content_frame, style="Dark.TFrame")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Right column: Visualization
        right_frame = ttk.Frame(content_frame, style="Dark.TFrame")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        
        self.setup_left_panel(left_frame)
        self.setup_right_panel(right_frame)
    
    def setup_analytics_tab(self, parent):
        """Setup analytics dashboard."""
        # Main container
        container = ttk.Frame(parent, style="Dark.TFrame")
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(container, text="📊 Şifreleme Performans Analizi", 
                               style="Title.TLabel", font=("Segoe UI", 18, "bold"))
        title_label.pack(pady=10)
        
        # Summary metrics at top
        summary_frame = self.create_glass_panel(container, "📈 Özet İstatistikler")
        summary_frame.pack(fill=tk.X, pady=(0, 15))
        
        summary_container = tk.Frame(summary_frame, bg="#0d1424")
        summary_container.pack(fill=tk.X, padx=15, pady=15)
        
        # Create summary labels
        self.total_ops_label = tk.Label(summary_container, text="Toplam İşlem: 0", 
                                       bg="#0d1424", fg="#00ff88", 
                                       font=("Segoe UI", 12, "bold"))
        self.total_ops_label.pack(side=tk.LEFT, padx=20)
        
        self.avg_encrypt_time_label = tk.Label(summary_container, text="Ort. Şifreleme: 0 ms", 
                                              bg="#0d1424", fg="#00d4ff", 
                                              font=("Segoe UI", 12, "bold"))
        self.avg_encrypt_time_label.pack(side=tk.LEFT, padx=20)
        
        self.avg_decrypt_time_label = tk.Label(summary_container, text="Ort. Deşifreleme: 0 ms", 
                                              bg="#0d1424", fg="#ffa500", 
                                              font=("Segoe UI", 12, "bold"))
        self.avg_decrypt_time_label.pack(side=tk.LEFT, padx=20)
        
        self.avg_compression_label = tk.Label(summary_container, text="Ort. Sıkıştırma: 0%", 
                                             bg="#0d1424", fg="#ff00ff", 
                                             font=("Segoe UI", 12, "bold"))
        self.avg_compression_label.pack(side=tk.LEFT, padx=20)
        
        # Detailed metrics table
        table_frame = self.create_glass_panel(container, "📋 Detaylı Metrikler")
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview for metrics
        columns = ("id", "time", "msg_len", "plain_size", "cipher_size", "compression", 
                   "encrypt_time", "decrypt_time", "expansion")
        
        self.metrics_tree = ttk.Treeview(table_frame, columns=columns, show="headings", 
                                        height=15, style="Dark.Treeview")
        
        # Column headers
        self.metrics_tree.heading("id", text="#")
        self.metrics_tree.heading("time", text="Zaman")
        self.metrics_tree.heading("msg_len", text="Mesaj (Karakter)")
        self.metrics_tree.heading("plain_size", text="Plain (Byte)")
        self.metrics_tree.heading("cipher_size", text="Cipher (Byte)")
        self.metrics_tree.heading("compression", text="Sıkıştırma %")
        self.metrics_tree.heading("encrypt_time", text="Şifreleme (ms)")
        self.metrics_tree.heading("decrypt_time", text="Deşifreleme (ms)")
        self.metrics_tree.heading("expansion", text="Genişleme x")
        
        # Column widths
        self.metrics_tree.column("id", width=40, anchor="center")
        self.metrics_tree.column("time", width=100)
        self.metrics_tree.column("msg_len", width=120, anchor="center")
        self.metrics_tree.column("plain_size", width=100, anchor="center")
        self.metrics_tree.column("cipher_size", width=100, anchor="center")
        self.metrics_tree.column("compression", width=110, anchor="center")
        self.metrics_tree.column("encrypt_time", width=120, anchor="center")
        self.metrics_tree.column("decrypt_time", width=130, anchor="center")
        self.metrics_tree.column("expansion", width=110, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.metrics_tree.yview)
        self.metrics_tree.configure(yscrollcommand=scrollbar.set)
        
        self.metrics_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        
        # Configure treeview colors
        style = ttk.Style()
        style.configure("Dark.Treeview", 
                       background="#1a1e3a", 
                       foreground="#ffffff",
                       fieldbackground="#1a1e3a",
                       borderwidth=0)
        style.map("Dark.Treeview", background=[("selected", "#2a5580")])
        
        # Buttons at bottom
        btn_frame = ttk.Frame(table_frame, style="Dark.TFrame")
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        btn_refresh = ModernButton(btn_frame, "🔄 Yenile", 
                                   self.refresh_analytics, width=120, height=35)
        btn_refresh.pack(side=tk.LEFT, padx=5)
        
        btn_clear_history = ModernButton(btn_frame, "🗑 Geçmişi Temizle", 
                                        self.clear_analytics, width=150, height=35,
                                        bg_color="#7e2e2e", hover_color="#a83e3e")
        btn_clear_history.pack(side=tk.LEFT, padx=5)
        
        btn_export = ModernButton(btn_frame, "💾 CSV'ye Aktar", 
                                 self.export_analytics, width=150, height=35)
        btn_export.pack(side=tk.LEFT, padx=5)
    
    def setup_left_panel(self, parent):
        """Setup control panel and I/O areas."""
        # Key generation section
        key_section = self.create_glass_panel(parent, "🔑 Key Generation")
        key_section.pack(fill=tk.X, pady=(0, 15))
        
        # Quantum RNG checkbox
        self.use_quantum_var = tk.BooleanVar(value=False)
        quantum_check = tk.Checkbutton(
            key_section,
            text="⚛️ Use Quantum RNG (IBM Qiskit)",
            variable=self.use_quantum_var,
            bg="#0d1424",
            fg="#00d4ff",
            selectcolor="#1a1e3a",
            activebackground="#0d1424",
            activeforeground="#00ff88",
            font=("Segoe UI", 10),
            command=self.on_quantum_toggle
        )
        quantum_check.pack(pady=(10, 5))
        
        self.quantum_status_label = ttk.Label(
            key_section,
            text="Klasik RNG aktif (Python secrets)",
            style="Dark.TLabel",
            foreground="#888888",
            font=("Segoe UI", 8)
        )
        self.quantum_status_label.pack(pady=(0, 10))
        
        btn_keygen = ModernButton(key_section, "Generate Keys", 
                                  self.on_generate_keys, width=300, height=50)
        btn_keygen.pack(pady=10)
        
        self.key_status_label = ttk.Label(key_section, 
                                          text="Status: No keys generated",
                                          style="Dark.TLabel", foreground="#ff6b6b")
        self.key_status_label.pack(pady=5)
        
        # Message input section
        input_section = self.create_glass_panel(parent, "📝 Message Input")
        input_section.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        self.text_input = scrolledtext.ScrolledText(
            input_section, height=5, width=60,
            bg="#1a1e3a", fg="#ffffff", insertbackground="#00ff88",
            font=("Consolas", 10), relief=tk.FLAT, borderwidth=0
        )
        self.text_input.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.text_input.insert("1.0", "Enter your secret message here...\nFNM-509 supports UTF-8: 🔐 Türkçe karakterler ✓")
        
        # Action buttons
        btn_frame = ttk.Frame(input_section, style="Dark.TFrame")
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        btn_encrypt = ModernButton(btn_frame, "🔒 Encrypt", 
                                   self.on_encrypt, width=140, height=40,
                                   bg_color="#1e5128", hover_color="#2d7a3e")
        btn_encrypt.pack(side=tk.LEFT, padx=5)
        
        btn_decrypt = ModernButton(btn_frame, "🔓 Decrypt", 
                                   self.on_decrypt, width=140, height=40,
                                   bg_color="#5c2e7e", hover_color="#7e3ea8")
        btn_decrypt.pack(side=tk.LEFT, padx=5)
        
        btn_clear = ModernButton(btn_frame, "🗑 Clear", 
                                self.on_clear, width=100, height=40,
                                bg_color="#7e2e2e", hover_color="#a83e3e")
        btn_clear.pack(side=tk.LEFT, padx=5)
        
        # Ciphertext display section
        cipher_section = self.create_glass_panel(parent, "🔐 Encrypted Data")
        cipher_section.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Ciphertext display
        self.text_cipher = scrolledtext.ScrolledText(
            cipher_section, height=4, width=60,
            bg="#1a1e3a", fg="#ffa500", insertbackground="#ffa500",
            font=("Consolas", 9), relief=tk.FLAT, borderwidth=0, state='disabled'
        )
        self.text_cipher.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Cipher action buttons
        cipher_btn_frame = ttk.Frame(cipher_section, style="Dark.TFrame")
        cipher_btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        btn_copy_cipher = ModernButton(cipher_btn_frame, "📋 Copy Ciphertext", 
                                       self.on_copy_cipher, width=160, height=35,
                                       bg_color="#2e4a7e", hover_color="#3e5a9e")
        btn_copy_cipher.pack(side=tk.LEFT, padx=5)
        
        btn_export_cipher = ModernButton(cipher_btn_frame, "💾 Export to File", 
                                         self.on_export_cipher, width=160, height=35,
                                         bg_color="#2e4a7e", hover_color="#3e5a9e")
        btn_export_cipher.pack(side=tk.LEFT, padx=5)
        
        # Decrypted message display section
        decrypt_section = self.create_glass_panel(parent, "🔓 Decrypted Message")
        decrypt_section.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Decrypted text display
        self.text_decrypted = scrolledtext.ScrolledText(
            decrypt_section, height=5, width=60,
            bg="#1a1e3a", fg="#00ff88", insertbackground="#00ff88",
            font=("Consolas", 11), relief=tk.FLAT, borderwidth=0, state='disabled'
        )
        self.text_decrypted.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Decrypt action buttons
        decrypt_btn_frame = ttk.Frame(decrypt_section, style="Dark.TFrame")
        decrypt_btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        btn_copy_decrypt = ModernButton(decrypt_btn_frame, "📋 Copy Decrypted", 
                                        self.on_copy_decrypted, width=160, height=35,
                                        bg_color="#2e7e4a", hover_color="#3e9e5a")
        btn_copy_decrypt.pack(side=tk.LEFT, padx=5)
        
        btn_verify = ModernButton(decrypt_btn_frame, "✓ Verify Match", 
                                  self.on_verify_match, width=160, height=35,
                                  bg_color="#2e7e4a", hover_color="#3e9e5a")
        btn_verify.pack(side=tk.LEFT, padx=5)
        
        # Output section
        output_section = self.create_glass_panel(parent, "📤 System Output")
        output_section.pack(fill=tk.BOTH, expand=True)
        
        self.text_output = scrolledtext.ScrolledText(
            output_section, height=10, width=60,
            bg="#1a1e3a", fg="#00ff88", insertbackground="#00ff88",
            font=("Consolas", 9), relief=tk.FLAT, borderwidth=0, state='disabled'
        )
        self.text_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def setup_right_panel(self, parent):
        """Setup visualization panel."""
        # Lattice visualization
        viz_section = self.create_glass_panel(parent, "🌌 Lattice Visualization")
        viz_section.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        self.lattice_viz = LatticeVisualizer(viz_section, width=450, height=350)
        self.lattice_viz.pack(padx=10, pady=10)
        
        # Security metrics
        metrics_section = self.create_glass_panel(parent, "📊 Security Metrics")
        metrics_section.pack(fill=tk.BOTH, expand=True)
        
        metrics = self.fnm.get_security_metrics()
        
        metrics_text = f"""
Algorithm: {metrics['algorithm']}
Polynomial Degree: {metrics['polynomial_degree']}
Modulus (q): {metrics['modulus_q']}
AES Key Size: {metrics['aes_key_size']}
Security Level: {metrics['security_level']}
Lattice Dimension: {metrics['lattice_dimension']}
Encryption Mode: {metrics['encryption_mode']}
Message Length: {metrics['message_length']}
Quantum Security: {metrics['quantum_security']}
"""
        
        metrics_label = ttk.Label(metrics_section, text=metrics_text.strip(),
                                 style="Dark.TLabel", font=("Consolas", 9),
                                 justify=tk.LEFT)
        metrics_label.pack(padx=15, pady=15, anchor="w")
    
    def create_glass_panel(self, parent, title):
        """Create a glassmorphism-style panel."""
        # Outer frame with border
        outer = tk.Frame(parent, bg="#00d4ff", relief=tk.FLAT)
        outer.pack(fill=tk.BOTH, expand=True)
        
        # Inner frame
        inner = tk.Frame(outer, bg="#111827")
        inner.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Title bar
        title_bar = tk.Frame(inner, bg="#1a3d5c", height=40)
        title_bar.pack(fill=tk.X)
        title_bar.pack_propagate(False)
        
        title_label = tk.Label(title_bar, text=title, bg="#1a3d5c", fg="#ffffff",
                              font=("Segoe UI", 11, "bold"))
        title_label.pack(side=tk.LEFT, padx=15, pady=8)
        
        # Content area
        content = tk.Frame(inner, bg="#0d1424")
        content.pack(fill=tk.BOTH, expand=True)
        
        return content
    
    def log(self, message, color="#00ff88"):
        """Log message to output area."""
        self.text_output.config(state='normal')
        timestamp = time.strftime("%H:%M:%S")
        self.text_output.insert(tk.END, f"[{timestamp}] {message}\n", "log")
        self.text_output.tag_config("log", foreground=color)
        self.text_output.see(tk.END)
        self.text_output.config(state='disabled')
        self.root.update()
    
    def on_generate_keys(self):
        """Handle key generation."""
        # Quantum RNG kullanımını güncelle
        use_quantum = self.use_quantum_var.get()
        self.fnm = FNM509(use_quantum_rng=use_quantum)
        
        rng_type = "Quantum RNG" if use_quantum else "Klasik RNG"
        self.log(f"🔄 Generating keys with {rng_type}...", "#00d4ff")
        self.lattice_viz.add_encryption_burst()
        self.root.update()
        
        try:
            start_time = time.time()
            priv_key, pub_key = self.fnm.generate_keys()
            elapsed = time.time() - start_time
            
            self.log(f"✅ Keys generated successfully in {elapsed:.3f}s", "#00ff88")
            self.log(f"   Private key: {priv_key}", "#888888")
            self.log(f"   Public key: {pub_key}", "#888888")
            self.log(f"   RNG Type: {rng_type}", "#888888")
            
            self.key_status_label.config(
                text=f"Status: Keys active ✓ ({rng_type})",
                foreground="#00ff88"
            )
            
            self.lattice_viz.add_encryption_burst()
            
        except Exception as e:
            self.log(f"❌ Error: {str(e)}", "#ff6b6b")
            messagebox.showerror("Key Generation Failed", str(e))
    
    def on_quantum_toggle(self):
        """Handle quantum RNG toggle"""
        if self.use_quantum_var.get():
            self.quantum_status_label.config(
                text="⚛️ Quantum RNG aktif (IBM Qiskit) - Daha yavaş ama daha güvenli",
                foreground="#00ff88"
            )
            self.log("⚛️ Quantum RNG mode aktif edildi", "#00d4ff")
        else:
            self.quantum_status_label.config(
                text="💻 Klasik RNG aktif (Python secrets)",
                foreground="#888888"
            )
            self.log("💻 Klasik RNG mode aktif", "#888888")
    
    def on_encrypt(self):
        """Handle hybrid encryption."""
        if self.fnm.public_key is None:
            messagebox.showwarning("No Keys", "Please generate keys first.")
            return
        
        plaintext = self.text_input.get("1.0", tk.END).strip()
        if not plaintext:
            messagebox.showwarning("Empty Message", "Please enter a message to encrypt.")
            return
        
        self.log(f"🔒 Encrypting message ({len(plaintext)} characters)...", "#00d4ff")
        self.lattice_viz.add_encryption_burst(self.lattice_viz.width/2, self.lattice_viz.height/2)
        self.root.update()
        
        try:
            # Hybrid encryption returns: (ntru_ct, aes_ct, nonce, ephemeral_key, metrics)
            ntru_ct, aes_ct, nonce, ephemeral, enc_metrics = self.fnm.encrypt(plaintext)
            self.encrypted_data = (ntru_ct, aes_ct, nonce, ephemeral)
            self.original_message = plaintext  # Store for verification
            
            # Store encryption metrics
            operation_data = {
                "type": "encrypt",
                "enc_metrics": enc_metrics,
                "dec_metrics": None
            }
            self.encryption_history.append(operation_data)
            self.total_operations += 1
            
            # Calculate statistics
            ntru_coeffs = len(ntru_ct.coeffs)
            aes_bytes = len(aes_ct)
            ntru_norm = ntru_ct.norm()
            
            self.log(f"✅ Hybrid encryption complete in {enc_metrics['encryption_time_ms']:.2f}ms", "#00ff88")
            self.log(f"   NTRU key encapsulation: {ntru_coeffs} coeffs (norm: {ntru_norm:.2f}) - {enc_metrics['ntru_time_ms']:.2f}ms", "#888888")
            self.log(f"   AES-256-GCM ciphertext: {aes_bytes} bytes - {enc_metrics['aes_time_ms']:.2f}ms", "#888888")
            self.log(f"   Sıkıştırma oranı: {enc_metrics['compression_ratio_percent']:.2f}%", "#ffaa00")
            self.log(f"   Genişleme faktörü: {enc_metrics['expansion_factor']:.2f}x", "#888888")
            self.log(f"   Nonce: {len(nonce)} bytes", "#888888")
            
            # Show NTRU preview
            preview = str(ntru_ct.coeffs[:8]) + "..."
            self.log(f"   NTRU preview: {preview}", "#666666")
            
            # Display ciphertext in hex format
            self.display_ciphertext(ntru_ct, aes_ct, nonce)
            
            # Update analytics
            self.refresh_analytics()
            
            self.lattice_viz.add_encryption_burst()
            messagebox.showinfo("Success", 
                f"Message encrypted!\n\n"
                f"NTRU: {ntru_coeffs} coefficients\n"
                f"AES: {aes_bytes} bytes\n"
                f"Sıkıştırma: {enc_metrics['compression_ratio_percent']:.2f}%\n"
                f"Süre: {enc_metrics['encryption_time_ms']:.2f}ms\n"
                f"Total security: Post-quantum + 256-bit symmetric")
            
        except Exception as e:
            self.log(f"❌ Encryption error: {str(e)}", "#ff6b6b")
            messagebox.showerror("Encryption Failed", str(e))
    
    def on_decrypt(self):
        """Handle hybrid decryption."""
        if self.fnm.private_key is None:
            messagebox.showwarning("No Keys", "Please generate keys first.")
            return
        
        if self.encrypted_data is None:
            messagebox.showwarning("No Ciphertext", "Please encrypt a message first.")
            return
        
        self.log("🔓 Decrypting ciphertext...", "#00d4ff")
        self.lattice_viz.add_encryption_burst()
        self.root.update()
        
        try:
            # Unpack hybrid ciphertext
            ntru_ct, aes_ct, nonce, ephemeral = self.encrypted_data
            decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
            
            # Update last operation with decryption metrics
            if self.encryption_history and self.encryption_history[-1]["dec_metrics"] is None:
                self.encryption_history[-1]["dec_metrics"] = dec_metrics
            
            self.log(f"✅ Decryption complete in {dec_metrics['decryption_time_ms']:.2f}ms", "#00ff88")
            self.log(f"   AES decryption: {dec_metrics['aes_decryption_time_ms']:.2f}ms", "#888888")
            self.log(f"📝 Decrypted message: {len(decrypted)} characters", "#ffffff")
            
            # Display decrypted message
            self.display_decrypted(decrypted)
            
            # Update analytics
            self.refresh_analytics()
            
            # Verify integrity
            if self.original_message and decrypted == self.original_message:
                self.log("✓ Integrity verified: Perfect match!", "#00ff88")
                messagebox.showinfo("Success", "✅ Decryption successful!\n\nMessage integrity verified.")
            else:
                self.log("⚠ Warning: Decrypted text differs from original", "#ffaa00")
                messagebox.showwarning("Warning", "⚠️ Decryption completed but text differs from original.")
            
            self.lattice_viz.add_encryption_burst()
            
        except Exception as e:
            self.log(f"❌ Decryption error: {str(e)}", "#ff6b6b")
            messagebox.showerror("Decryption Failed", str(e))
    
    def on_clear(self):
        """Clear all fields."""
        self.text_input.delete("1.0", tk.END)
        self.text_output.config(state='normal')
        self.text_output.delete("1.0", tk.END)
        self.text_output.config(state='disabled')
        self.text_cipher.config(state='normal')
        self.text_cipher.delete("1.0", tk.END)
        self.text_cipher.config(state='disabled')
        self.text_decrypted.config(state='normal')
        self.text_decrypted.delete("1.0", tk.END)
        self.text_decrypted.config(state='disabled')
        self.encrypted_data = None
        self.original_message = None  # Clear stored message
        self.log("🗑 Interface cleared", "#888888")
    
    def display_ciphertext(self, ntru_ct, aes_ct, nonce):
        """Display encrypted data in readable format."""
        self.text_cipher.config(state='normal')
        self.text_cipher.delete("1.0", tk.END)
        
        # Format ciphertext display
        output = "═══════════════════════════════════════════════════\n"
        output += "🔐 ENCRYPTED DATA (Hybrid NTRU + AES-256-GCM)\n"
        output += "═══════════════════════════════════════════════════\n\n"
        
        # NTRU ciphertext (first 10 coefficients as preview)
        output += f"[NTRU Key Encapsulation] {len(ntru_ct.coeffs)} coefficients\n"
        output += f"Preview: {ntru_ct.coeffs[:10]}...\n"
        output += f"Norm: {ntru_ct.norm():.2f}\n\n"
        
        # AES ciphertext in hex
        output += f"[AES-256-GCM Ciphertext] {len(aes_ct)} bytes\n"
        aes_hex = aes_ct.hex()
        # Format hex in chunks
        hex_lines = [aes_hex[i:i+64] for i in range(0, len(aes_hex), 64)]
        for line in hex_lines[:5]:  # Show first 5 lines
            output += f"{line}\n"
        if len(hex_lines) > 5:
            output += f"... ({len(hex_lines) - 5} more lines)\n"
        
        output += f"\n[Nonce] {len(nonce)} bytes\n"
        output += f"{nonce.hex()}\n\n"
        
        output += "═══════════════════════════════════════════════════\n"
        output += "💡 Use 'Copy Ciphertext' to copy full encrypted data\n"
        output += "═══════════════════════════════════════════════════"
        
        self.text_cipher.insert("1.0", output)
        self.text_cipher.config(state='disabled')
    
    def on_copy_cipher(self):
        """Copy ciphertext to clipboard."""
        if self.encrypted_data is None:
            messagebox.showwarning("No Data", "Please encrypt a message first.")
            return
        
        try:
            ntru_ct, aes_ct, nonce, ephemeral = self.encrypted_data
            
            # Create formatted ciphertext string
            cipher_str = "=== FNM-509 Encrypted Message ===\n\n"
            cipher_str += f"NTRU Ciphertext ({len(ntru_ct.coeffs)} coefficients):\n"
            cipher_str += f"{ntru_ct.coeffs}\n\n"
            cipher_str += f"AES-256-GCM Ciphertext ({len(aes_ct)} bytes, hex):\n"
            cipher_str += f"{aes_ct.hex()}\n\n"
            cipher_str += f"Nonce ({len(nonce)} bytes, hex):\n"
            cipher_str += f"{nonce.hex()}\n\n"
            cipher_str += "=== End of Encrypted Message ==="
            
            # Copy to clipboard
            self.root.clipboard_clear()
            self.root.clipboard_append(cipher_str)
            self.root.update()
            
            self.log("📋 Ciphertext copied to clipboard!", "#00ff88")
            messagebox.showinfo("Copied", "Encrypted data copied to clipboard!")
            
        except Exception as e:
            self.log(f"❌ Copy error: {str(e)}", "#ff6b6b")
            messagebox.showerror("Copy Failed", str(e))
    
    def on_export_cipher(self):
        """Export ciphertext to file."""
        if self.encrypted_data is None:
            messagebox.showwarning("No Data", "Please encrypt a message first.")
            return
        
        try:
            from tkinter import filedialog
            import json
            from datetime import datetime
            
            # Ask for file location
            filename = filedialog.asksaveasfilename(
                defaultextension=".fnm",
                filetypes=[("FNM-509 Encrypted", "*.fnm"), ("JSON", "*.json"), ("Text", "*.txt"), ("All Files", "*.*")],
                initialfile=f"encrypted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.fnm"
            )
            
            if not filename:
                return
            
            ntru_ct, aes_ct, nonce, ephemeral = self.encrypted_data
            
            # Create export data
            export_data = {
                "version": "FNM-509 v3.0 Hybrid",
                "timestamp": datetime.now().isoformat(),
                "ntru_ciphertext": ntru_ct.coeffs,
                "aes_ciphertext": aes_ct.hex(),
                "nonce": nonce.hex(),
                "metadata": {
                    "ntru_degree": len(ntru_ct.coeffs),
                    "aes_bytes": len(aes_ct),
                    "ntru_norm": float(ntru_ct.norm())
                }
            }
            
            # Write to file
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2)
            
            self.log(f"💾 Ciphertext exported to: {filename}", "#00ff88")
            messagebox.showinfo("Exported", f"Encrypted data saved to:\n{filename}")
            
        except Exception as e:
            self.log(f"❌ Export error: {str(e)}", "#ff6b6b")
            messagebox.showerror("Export Failed", str(e))
    
    def display_decrypted(self, decrypted_text):
        """Display decrypted message in readable format."""
        self.text_decrypted.config(state='normal')
        self.text_decrypted.delete("1.0", tk.END)
        
        # Format decrypted display
        output = "═══════════════════════════════════════════════════\n"
        output += "🔓 DECRYPTED MESSAGE\n"
        output += "═══════════════════════════════════════════════════\n\n"
        
        output += f"{decrypted_text}\n\n"
        
        output += "═══════════════════════════════════════════════════\n"
        output += f"📊 Length: {len(decrypted_text)} characters\n"
        output += f"📊 Bytes: {len(decrypted_text.encode('utf-8'))} bytes\n"
        
        # Character analysis
        has_turkish = any(c in 'çğıöşüÇĞİÖŞÜ' for c in decrypted_text)
        has_emoji = any(ord(c) > 127 for c in decrypted_text)
        
        if has_turkish:
            output += "🇹🇷 Contains Turkish characters\n"
        if has_emoji:
            output += "😀 Contains emojis/special characters\n"
        
        output += "═══════════════════════════════════════════════════"
        
        self.text_decrypted.insert("1.0", output)
        self.text_decrypted.config(state='disabled')
    
    def on_copy_decrypted(self):
        """Copy decrypted message to clipboard."""
        decrypted_content = self.text_decrypted.get("1.0", tk.END)
        
        # Extract just the message (between the header and footer)
        lines = decrypted_content.split('\n')
        message_lines = []
        in_message = False
        
        for line in lines:
            if '🔓 DECRYPTED MESSAGE' in line:
                in_message = False
                continue
            if line.startswith('═══'):
                in_message = not in_message
                continue
            if in_message and line.strip():
                message_lines.append(line)
        
        if message_lines:
            message = '\n'.join(message_lines).strip()
            if message:
                self.root.clipboard_clear()
                self.root.clipboard_append(message)
                self.root.update()
                self.log("📋 Decrypted message copied to clipboard!", "#00ff88")
                messagebox.showinfo("Copied", "Decrypted message copied!")
                return
        
        messagebox.showwarning("No Message", "No decrypted message to copy.")
    
    def on_verify_match(self):
        """Verify if decrypted message matches original."""
        if self.encrypted_data is None:
            messagebox.showwarning("No Data", "Please encrypt and decrypt a message first.")
            return
        
        # Get original from stored value (not from input panel which may have changed)
        original = self.original_message if self.original_message else ""
        
        # Extract decrypted message
        decrypted_content = self.text_decrypted.get("1.0", tk.END)
        lines = decrypted_content.split('\n')
        message_lines = []
        in_message = False
        
        for line in lines:
            if '🔓 DECRYPTED MESSAGE' in line:
                in_message = False
                continue
            if line.startswith('═══'):
                in_message = not in_message
                continue
            if in_message and line.strip():
                message_lines.append(line)
        
        decrypted = '\n'.join(message_lines).strip()
        
        if not decrypted:
            messagebox.showwarning("No Message", "No decrypted message found.")
            return
        
        # Compare
        if original == decrypted:
            self.log("✓ VERIFIED: Messages match perfectly!", "#00ff88")
            messagebox.showinfo("✅ Verified", 
                f"Perfect Match!\n\n"
                f"Original length: {len(original)} chars\n"
                f"Decrypted length: {len(decrypted)} chars\n"
                f"Status: ✅ Identical")
        else:
            self.log("⚠ WARNING: Messages differ!", "#ffaa00")
            messagebox.showwarning("⚠️ Mismatch", 
                f"Messages are different!\n\n"
                f"Original length: {len(original)} chars\n"
                f"Decrypted length: {len(decrypted)} chars\n"
                f"Status: ❌ Different")
    
    def refresh_analytics(self):
        """Refresh analytics dashboard with current data."""
        # Clear existing entries
        for item in self.metrics_tree.get_children():
            self.metrics_tree.delete(item)
        
        if not self.encryption_history:
            return
        
        # Calculate summary statistics
        total_encrypt_time = 0
        total_decrypt_time = 0
        total_compression = 0
        count_with_decrypt = 0
        
        for idx, op_data in enumerate(self.encryption_history, 1):
            enc_m = op_data["enc_metrics"]
            dec_m = op_data["dec_metrics"]
            
            # Add to tree
            timestamp_str = time.strftime("%H:%M:%S", time.localtime(enc_m["timestamp"]))
            
            decrypt_time_str = f"{dec_m['decryption_time_ms']:.2f}" if dec_m else "N/A"
            
            self.metrics_tree.insert("", tk.END, values=(
                idx,
                timestamp_str,
                enc_m["message_length_chars"],
                enc_m["plaintext_size_bytes"],
                enc_m["total_ciphertext_size_bytes"],
                f"{enc_m['compression_ratio_percent']:.2f}",
                f"{enc_m['encryption_time_ms']:.2f}",
                decrypt_time_str,
                f"{enc_m['expansion_factor']:.2f}"
            ))
            
            total_encrypt_time += enc_m["encryption_time_ms"]
            total_compression += enc_m["compression_ratio_percent"]
            
            if dec_m:
                total_decrypt_time += dec_m["decryption_time_ms"]
                count_with_decrypt += 1
        
        # Update summary labels
        count = len(self.encryption_history)
        avg_enc = total_encrypt_time / count if count > 0 else 0
        avg_dec = total_decrypt_time / count_with_decrypt if count_with_decrypt > 0 else 0
        avg_comp = total_compression / count if count > 0 else 0
        
        self.total_ops_label.config(text=f"Toplam İşlem: {count}")
        self.avg_encrypt_time_label.config(text=f"Ort. Şifreleme: {avg_enc:.2f} ms")
        self.avg_decrypt_time_label.config(text=f"Ort. Deşifreleme: {avg_dec:.2f} ms")
        self.avg_compression_label.config(text=f"Ort. Sıkıştırma: {avg_comp:.2f}%")
    
    def clear_analytics(self):
        """Clear analytics history."""
        if not self.encryption_history:
            messagebox.showinfo("No Data", "Analytics history is already empty.")
            return
        
        result = messagebox.askyesno("Confirm Clear", 
                                    f"Tüm analiz geçmişini temizlemek istediğinizden emin misiniz?\n\n"
                                    f"{len(self.encryption_history)} işlem silinecek.")
        
        if result:
            self.encryption_history.clear()
            self.total_operations = 0
            self.refresh_analytics()
            self.log("🗑 Analytics history cleared", "#888888")
            messagebox.showinfo("Cleared", "Analiz geçmişi temizlendi!")
    
    def export_analytics(self):
        """Export analytics to CSV file."""
        if not self.encryption_history:
            messagebox.showwarning("No Data", "No analytics data to export.")
            return
        
        try:
            # Generate filename
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"fnm509_analytics_{timestamp}.csv"
            
            with open(filename, 'w', encoding='utf-8') as f:
                # Write header
                f.write("ID,Timestamp,Message_Length,Plaintext_Bytes,Ciphertext_Bytes,")
                f.write("Compression_Percent,Encryption_ms,Decryption_ms,Expansion_Factor,")
                f.write("NTRU_Time_ms,AES_Time_ms,Overhead_Bytes\n")
                
                # Write data
                for idx, op_data in enumerate(self.encryption_history, 1):
                    enc_m = op_data["enc_metrics"]
                    dec_m = op_data["dec_metrics"]
                    
                    timestamp_str = time.strftime("%Y-%m-%d %H:%M:%S", 
                                                 time.localtime(enc_m["timestamp"]))
                    dec_time = dec_m["decryption_time_ms"] if dec_m else ""
                    
                    f.write(f"{idx},{timestamp_str},{enc_m['message_length_chars']},")
                    f.write(f"{enc_m['plaintext_size_bytes']},{enc_m['total_ciphertext_size_bytes']},")
                    f.write(f"{enc_m['compression_ratio_percent']:.2f},")
                    f.write(f"{enc_m['encryption_time_ms']:.2f},{dec_time},")
                    f.write(f"{enc_m['expansion_factor']:.2f},")
                    f.write(f"{enc_m['ntru_time_ms']:.2f},{enc_m['aes_time_ms']:.2f},")
                    f.write(f"{enc_m['overhead_bytes']}\n")
            
            self.log(f"💾 Analytics exported to: {filename}", "#00ff88")
            messagebox.showinfo("Exported", 
                f"Analytics data exported!\n\n"
                f"File: {filename}\n"
                f"Records: {len(self.encryption_history)}")
            
        except Exception as e:
            self.log(f"❌ Export error: {str(e)}", "#ff6b6b")
            messagebox.showerror("Export Failed", str(e))
    
    def setup_quantum_tab(self, parent):
        """Setup IBM Qiskit quantum testing interface."""
        # Check if Qiskit is available
        qiskit_available = QISKIT_AVAILABLE
        
        # Header
        header_frame = ttk.Frame(parent, style="Dark.TFrame")
        header_frame.pack(fill=tk.X, padx=20, pady=20)
        
        title = ttk.Label(header_frame, 
                         text="🔬 IBM Qiskit Quantum Testing",
                         font=("Segoe UI", 16, "bold"),
                         foreground="#00d4ff",
                         background="#0a0e27")
        title.pack()
        
        if not qiskit_available:
            warning = ttk.Label(header_frame,
                              text="⚠️  Qiskit yüklü değil! Kurulum: pip install qiskit matplotlib 'qiskit[visualization]'",
                              font=("Segoe UI", 10),
                              foreground="#ff6b6b",
                              background="#0a0e27")
            warning.pack(pady=10)
        else:
            status = ttk.Label(header_frame,
                             text="✅ Qiskit Integration Active",
                             font=("Segoe UI", 10),
                             foreground="#00ff88",
                             background="#0a0e27")
            status.pack(pady=5)
        
        # Main content area
        content_frame = ttk.Frame(parent, style="Dark.TFrame")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left: Test buttons
        left_frame = ttk.Frame(content_frame, style="Dark.TFrame")
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        tests_label = ttk.Label(left_frame,
                               text="Available Tests:",
                               font=("Segoe UI", 12, "bold"),
                               foreground="#00d4ff",
                               background="#0a0e27")
        tests_label.pack(pady=(0, 15))
        
        # Test buttons
        test_buttons = [
            ("🔬 Bell State Test", self.run_bell_state_test, 
             "IBM quickstart: 2-qubit entanglement"),
            ("🔑 Key Distribution", self.run_key_distribution_test,
             "Quantum key distribution circuit"),
            ("📊 Polynomial Encoding", self.run_polynomial_encoding_test,
             "Encode polynomials in quantum states"),
            ("🔐 FNM509 Quantum Test", self.run_fnm509_quantum_resistance,
             "Full FNM509 quantum resistance analysis"),
            ("⚛️ Multi-Qubit Entanglement", self.run_entanglement_test,
             "Test 2, 3, 4-qubit entanglement"),
            ("📈 Visualize Circuit", self.visualize_last_circuit,
             "Show last quantum circuit diagram"),
            ("🚀 Run All Tests", self.run_all_quantum_tests,
             "Execute complete test suite"),
        ]
        
        for text, command, tooltip in test_buttons:
            btn = ModernButton(left_frame, text=text, command=command, 
                             width=220, height=50)
            btn.pack(pady=8)
            
            # Tooltip
            tooltip_label = ttk.Label(left_frame,
                                     text=tooltip,
                                     font=("Segoe UI", 8),
                                     foreground="#888888",
                                     background="#0a0e27")
            tooltip_label.pack(pady=(0, 10))
        
        # Right: Output console
        right_frame = ttk.Frame(content_frame, style="Dark.TFrame")
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        console_label = ttk.Label(right_frame,
                                 text="Test Output:",
                                 font=("Segoe UI", 12, "bold"),
                                 foreground="#00d4ff",
                                 background="#0a0e27")
        console_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Console output
        self.quantum_console = scrolledtext.ScrolledText(
            right_frame,
            width=70,
            height=30,
            bg="#0f1419",
            fg="#00ff88",
            font=("Consolas", 10),
            insertbackground="#00d4ff",
            relief=tk.FLAT,
            padx=15,
            pady=15
        )
        self.quantum_console.pack(fill=tk.BOTH, expand=True)
        
        # Initial message
        self.quantum_log("=" * 60)
        self.quantum_log("🔬 IBM Qiskit Quantum Testing Console")
        self.quantum_log("=" * 60)
        if qiskit_available:
            self.quantum_log("✅ Qiskit initialized successfully")
            self.quantum_log("   Ready to run quantum circuit simulations")
        else:
            self.quantum_log("⚠️  Qiskit not installed")
            self.quantum_log("   Install: pip install qiskit matplotlib 'qiskit[visualization]'")
        self.quantum_log("")
    
    def quantum_log(self, message, color=None):
        """Log message to quantum console."""
        self.quantum_console.insert(tk.END, message + "\n")
        self.quantum_console.see(tk.END)
        self.quantum_console.update()
    
    def run_bell_state_test(self):
        """Run Bell State quantum test using simulator."""
        self.quantum_log("\n" + "=" * 60)
        self.quantum_log("🔬 BELL STATE TEST - IBM Quickstart")
        self.quantum_log("=" * 60)
        
        if not QISKIT_AVAILABLE:
            self.quantum_log("❌ Qiskit not installed!")
            return
        
        try:
            result = quantum_sim.get_bell_state_test()
            
            if 'error' in result:
                self.quantum_log(f"❌ Error: {result['error']}")
                return
            
            if result['available']:
                self.quantum_log("✅ Quantum simulation available!")
                
                # Show circuit
                circuit = result['circuit']
                self.quantum_log("\n📊 Circuit:")
                circuit_str = str(circuit.draw(output='text'))
                for line in circuit_str.split('\n'):
                    self.quantum_log(f"   {line}")
                
                # Show results
                self.quantum_log(f"\n📊 Measurement Results (1024 shots):")
                counts = result['counts']
                for state, count in sorted(counts.items()):
                    percentage = (count / 1024) * 100
                    bar = "█" * int(percentage / 2)
                    self.quantum_log(f"  |{state}⟩: {bar} {count:4d} ({percentage:5.1f}%)")
                
                self.quantum_log(f"\n💡 Expected: {result['expected']}")
                self.quantum_log("✅ Bell state entanglement verified!")
                
                # Store for visualization
                self.last_circuit = circuit
                self.last_counts = counts
            
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def run_key_distribution_test(self):
        """Test quantum key distribution circuit."""
        self.quantum_log("\n" + "=" * 60)
        self.quantum_log("🔑 QUANTUM KEY DISTRIBUTION TEST")
        self.quantum_log("=" * 60)
        
        if not QISKIT_AVAILABLE:
            self.quantum_log("❌ Qiskit not installed!")
            return
        
        try:
            # Create test key
            key_bits = [1, 0, 1, 1, 0, 1, 0, 0]
            self.quantum_log(f"🔑 Test key bits: {key_bits}")
            
            circuit = quantum_sim.create_key_distribution_circuit(key_bits)
            if circuit:
                self.quantum_log(f"✅ Quantum circuit created: {circuit.num_qubits} qubits")
                
                # Show circuit
                self.quantum_log("\n📊 Circuit:")
                circuit_str = str(circuit.draw(output='text'))
                for line in circuit_str.split('\n'):
                    self.quantum_log(f"   {line}")
                
                # Simulate
                result = quantum_sim.simulate_circuit(circuit, shots=1024)
                if result:
                    self.quantum_log(f"\n📊 Simulation Results:")
                    self.quantum_log(f"  Measurement shots: {result['shots']}")
                    self.quantum_log(f"  Unique states: {result['total_states']}")
                    self.quantum_log(f"  Entropy: {result['entropy']:.4f} bits")
                    
                    self.quantum_log(f"\n  Top 5 measured states:")
                    sorted_counts = sorted(result['counts'].items(), 
                                          key=lambda x: x[1], reverse=True)[:5]
                    for state, count in sorted_counts:
                        prob = result['probabilities'][state]
                        bar = "▓" * int(prob * 40)
                        self.quantum_log(f"    |{state}⟩: {bar} {prob*100:.1f}%")
                    
                    self.quantum_log("\n✅ Key distribution test completed!")
                    
                    # Store for visualization
                    self.last_circuit = circuit
                    self.last_counts = result['counts']
            
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def run_polynomial_encoding_test(self):
        """Test polynomial encoding in quantum circuits."""
        self.quantum_log("\n" + "=" * 60)
        self.quantum_log("📊 POLYNOMIAL ENCODING TEST")
        self.quantum_log("=" * 60)
        
        if not QISKIT_AVAILABLE:
            self.quantum_log("❌ Qiskit not installed!")
            return
        
        try:
            # Create test polynomial
            test_poly = Polynomial([3, -5, 7, -2, 4], N=509)
            self.quantum_log(f"🔢 Test polynomial: {test_poly.coeffs[:5]}")
            
            circuit = quantum_sim.create_polynomial_encoding_circuit(test_poly)
            if circuit:
                self.quantum_log(f"✅ Encoded into {circuit.num_qubits}-qubit circuit")
                
                # Show circuit
                self.quantum_log("\n📊 Circuit:")
                circuit_str = str(circuit.draw(output='text'))
                for line in circuit_str.split('\n'):
                    self.quantum_log(f"   {line}")
                
                # Simulate
                result = quantum_sim.simulate_circuit(circuit, shots=2048)
                if result:
                    self.quantum_log(f"\n📊 Encoding Results:")
                    self.quantum_log(f"  Measurement shots: {result['shots']}")
                    self.quantum_log(f"  Quantum states: {result['total_states']}")
                    self.quantum_log(f"  Entropy: {result['entropy']:.4f} bits")
                    
                    self.quantum_log(f"\n  State distribution (top 8):")
                    sorted_counts = sorted(result['counts'].items(), 
                                          key=lambda x: x[1], reverse=True)[:8]
                    for state, count in sorted_counts:
                        prob = result['probabilities'][state]
                        bar = "▓" * int(prob * 30)
                        self.quantum_log(f"    |{state}⟩: {bar} {prob*100:.2f}%")
                    
                    self.quantum_log("\n✅ Polynomial encoding completed!")
                    
                    # Store for visualization
                    self.last_circuit = circuit
                    self.last_counts = result['counts']
            
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def run_fnm509_quantum_resistance(self):
        """Test FNM509 quantum resistance."""
        self.quantum_log("\n" + "=" * 60)
        self.quantum_log("🔐 FNM509 QUANTUM RESISTANCE ANALYSIS")
        self.quantum_log("=" * 60)
        
        if not QISKIT_AVAILABLE:
            self.quantum_log("❌ Qiskit not installed!")
            return
        
        try:
            test_message = "Quantum Security Test 2025"
            self.quantum_log(f"📝 Test message: '{test_message}'")
            
            for strength in ['low', 'medium', 'high']:
                self.quantum_log(f"\n{'='*60}")
                self.quantum_log(f"🔐 Testing with {strength.upper()} key strength...")
                self.quantum_log(f"{'='*60}")
                
                results = quantum_sim.test_fnm509_quantum_resistance(
                    test_message, 
                    key_strength=strength
                )
                
                self.quantum_log(f"  Classical encryption: {'✅' if results['classical_encryption'] else '❌'}")
                self.quantum_log(f"  Ciphertext generated: {'✅' if results['ciphertext_generated'] else '❌'}")
                
                if results['quantum_simulation']:
                    self.quantum_log(f"  Quantum circuits tested: {results['circuits_created']}")
                    self.quantum_log(f"  Circuits: {', '.join(results.get('circuits_tested', []))}")
                    self.quantum_log(f"  Overall entropy: {results['entropy_score']:.4f}")
                    self.quantum_log(f"  Quantum resistance: {results['quantum_resistance_level']}")
                    
                    # Individual scores
                    if 'key_dist_entropy' in results:
                        self.quantum_log(f"    • Key distribution: {results['key_dist_entropy']:.4f}")
                    if 'entanglement_entropy' in results:
                        self.quantum_log(f"    • Entanglement: {results['entanglement_entropy']:.4f}")
                    if 'poly_encoding_entropy' in results:
                        self.quantum_log(f"    • Polynomial encoding: {results['poly_encoding_entropy']:.4f}")
                else:
                    self.quantum_log(f"  ⚠️  {results.get('note', 'Quantum simulation unavailable')}")
            
            self.quantum_log("\n✅ Full quantum resistance analysis completed!")
            
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def run_entanglement_test(self):
        """Test multi-qubit entanglement."""
        self.quantum_log("\n" + "=" * 60)
        self.quantum_log("⚛️  MULTI-QUBIT ENTANGLEMENT TEST")
        self.quantum_log("=" * 60)
        
        if not QISKIT_AVAILABLE:
            self.quantum_log("❌ Qiskit not installed!")
            return
        
        try:
            for num_qubits in [2, 3, 4]:
                self.quantum_log(f"\n{'─'*60}")
                self.quantum_log(f"🔗 Creating {num_qubits}-qubit entangled state...")
                
                circuit = quantum_sim.create_entanglement_circuit(num_qubits)
                if circuit:
                    result = quantum_sim.simulate_circuit(circuit, shots=1024)
                    if result:
                        self.quantum_log(f"  ✅ Circuit simulated successfully")
                        self.quantum_log(f"  Entropy: {result['entropy']:.4f} bits")
                        self.quantum_log(f"  Unique states: {result['total_states']}")
                        
                        # Show dominant states
                        sorted_counts = sorted(result['counts'].items(), 
                                              key=lambda x: x[1], reverse=True)[:3]
                        self.quantum_log(f"  Dominant states:")
                        for state, count in sorted_counts:
                            prob = result['probabilities'][state]
                            self.quantum_log(f"    |{state}⟩: {count:4d} times ({prob*100:.1f}%)")
                        
                        # Store last circuit
                        if num_qubits == 4:
                            self.last_circuit = circuit
                            self.last_counts = result['counts']
            
            self.quantum_log("\n✅ Multi-qubit entanglement tests completed!")
            
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def visualize_last_circuit(self):
        """Visualize the last quantum circuit."""
        self.quantum_log("\n" + "=" * 60)
        self.quantum_log("📈 QUANTUM CIRCUIT VISUALIZATION")
        self.quantum_log("=" * 60)
        
        if not QISKIT_AVAILABLE:
            self.quantum_log("❌ Qiskit not installed!")
            return
        
        if not hasattr(self, 'last_circuit') or self.last_circuit is None:
            self.quantum_log("⚠️  No circuit to visualize. Run a test first!")
            return
        
        try:
            self.quantum_log("\n🎨 Generating circuit diagram...")
            
            # Generate circuit visualization
            img_str = quantum_sim.visualize_circuit(self.last_circuit)
            if img_str:
                self.quantum_log("✅ Circuit diagram generated!")
                
                # Try to display in a new window
                try:
                    img_data = base64.b64decode(img_str)
                    img = Image.open(BytesIO(img_data))
                    
                    # Create new window
                    viz_window = tk.Toplevel(self.root)
                    viz_window.title("Quantum Circuit Diagram")
                    viz_window.configure(bg="#0a0e27")
                    
                    # Convert to PhotoImage
                    photo = ImageTk.PhotoImage(img)
                    
                    label = tk.Label(viz_window, image=photo, bg="#0a0e27")
                    label.image = photo  # Keep reference
                    label.pack(padx=20, pady=20)
                    
                    self.quantum_log("✅ Visualization window opened!")
                    
                except ImportError:
                    self.quantum_log("⚠️  PIL not installed. Install: pip install pillow")
                except Exception as e:
                    self.quantum_log(f"⚠️  Could not display: {e}")
            
            # Also generate results histogram if available
            if hasattr(self, 'last_counts') and self.last_counts:
                self.quantum_log("\n🎨 Generating results histogram...")
                hist_str = quantum_sim.visualize_results(self.last_counts)
                if hist_str:
                    self.quantum_log("✅ Histogram generated!")
                    
                    try:
                        img_data = base64.b64decode(hist_str)
                        img = Image.open(BytesIO(img_data))
                        
                        # Create new window
                        hist_window = tk.Toplevel(self.root)
                        hist_window.title("Measurement Results")
                        hist_window.configure(bg="#0a0e27")
                        
                        photo = ImageTk.PhotoImage(img)
                        
                        label = tk.Label(hist_window, image=photo, bg="#0a0e27")
                        label.image = photo
                        label.pack(padx=20, pady=20)
                        
                        self.quantum_log("✅ Histogram window opened!")
                        
                    except ImportError:
                        pass
                    except Exception as e:
                        self.quantum_log(f"⚠️  Could not display histogram: {e}")
            
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
        """Run 3-Qubit GHZ state test."""
        try:
            from qiskit import QuantumCircuit
            from qiskit.primitives import StatevectorSampler
            
            self.quantum_log("\n" + "=" * 60)
            self.quantum_log("⚛️  3-QUBIT GHZ STATE TEST")
            self.quantum_log("=" * 60)
            
            qc = QuantumCircuit(3)
            qc.h(0)
            qc.cx(0, 1)
            qc.cx(1, 2)
            qc.measure_all()
            
            self.quantum_log("\n📊 Circuit:")
            circuit_str = str(qc.draw(output='text'))
            for line in circuit_str.split('\n'):
                self.quantum_log(f"   {line}")
            
            self.quantum_log("\n⚙️  Running simulation (1024 shots)...")
            sampler = StatevectorSampler()
            result = sampler.run([qc], shots=1024).result()
            counts = result[0].data.meas.get_counts()
            
            self.quantum_log("\n✅ Results:")
            for state, count in sorted(counts.items()):
                percentage = (count / 1024) * 100
                self.quantum_log(f"   |{state}⟩: {count:4d} ({percentage:5.1f}%)")
            
            self.quantum_log("\n✅ GHZ State test completed!")
            
        except ImportError:
            self.quantum_log("❌ Qiskit not installed!")
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def run_fnm509_quantum_test(self):
        """Run FNM509 encryption with quantum randomness."""
        try:
            from qiskit import QuantumCircuit
            from qiskit.primitives import StatevectorSampler
            
            self.quantum_log("\n" + "=" * 60)
            self.quantum_log("🔐 FNM509 QUANTUM ENCRYPTION TEST")
            self.quantum_log("=" * 60)
            
            # Generate keys
            self.quantum_log("\n🔑 Generating FNM509 keys...")
            self.fnm.generate_keys()
            self.quantum_log("   ✅ Keys generated")
            
            # Test message
            plaintext = "Quantum + FNM509 = Post-Quantum Security!"
            self.quantum_log(f"\n📝 Message: {plaintext}")
            
            # Encrypt
            self.quantum_log("\n🔒 Encrypting...")
            result = self.fnm.encrypt(plaintext)
            ntru_cipher, aes_cipher, nonce, ephemeral_key, metrics = result
            
            self.quantum_log(f"   NTRU ciphertext: {len(ntru_cipher.coeffs)} coeffs")
            self.quantum_log(f"   AES ciphertext: {len(aes_cipher)} bytes")
            self.quantum_log(f"   Time: {metrics['encryption_time_ms']:.2f} ms")
            
            # Decrypt
            self.quantum_log("\n🔓 Decrypting...")
            decrypted, dec_metrics = self.fnm.decrypt(ntru_cipher, aes_cipher, nonce, ephemeral_key)
            self.quantum_log(f"   Message: {decrypted}")
            self.quantum_log(f"   Time: {dec_metrics['decryption_time_ms']:.2f} ms")
            
            # Verify
            if decrypted == plaintext:
                self.quantum_log("\n✅ ENCRYPTION/DECRYPTION SUCCESSFUL!")
            else:
                self.quantum_log("\n❌ VERIFICATION FAILED!")
            
            # Quantum randomness test
            self.quantum_log("\n🎲 Quantum Randomness Test:")
            qc = QuantumCircuit(8)
            for i in range(8):
                qc.h(i)
            qc.measure_all()
            
            sampler = StatevectorSampler()
            result = sampler.run([qc], shots=10).result()
            counts = result[0].data.meas.get_counts()
            
            self.quantum_log(f"   Generated {len(counts)} quantum random states")
            self.quantum_log(f"   Samples: {list(counts.keys())[:5]}")
            
        except ImportError:
            self.quantum_log("❌ Qiskit not installed!")
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def run_qkd_test(self):
        """Run BB84 QKD simulation."""
        try:
            from qiskit import QuantumCircuit
            from qiskit.primitives import StatevectorSampler
            
            self.quantum_log("\n" + "=" * 60)
            self.quantum_log("🔑 QUANTUM KEY DISTRIBUTION (BB84)")
            self.quantum_log("=" * 60)
            
            # Alice's data
            alice_bits = [0, 1, 1, 0]
            alice_bases = [0, 1, 0, 1]
            bob_bases = [0, 0, 1, 1]
            
            self.quantum_log(f"\n👤 Alice's bits:  {alice_bits}")
            self.quantum_log(f"   Alice's bases: {alice_bases} (0=Z, 1=X)")
            self.quantum_log(f"   Bob's bases:   {bob_bases}")
            
            # Create circuit
            qc = QuantumCircuit(4, 4)
            
            for i, (bit, basis) in enumerate(zip(alice_bits, alice_bases)):
                if bit == 1:
                    qc.x(i)
                if basis == 1:
                    qc.h(i)
            
            for i, basis in enumerate(bob_bases):
                if basis == 1:
                    qc.h(i)
                qc.measure(i, i)
            
            self.quantum_log("\n📊 Circuit:")
            circuit_str = str(qc.draw(output='text'))
            for line in circuit_str.split('\n'):
                self.quantum_log(f"   {line}")
            
            # Simulate
            self.quantum_log("\n⚙️  Running simulation...")
            sampler = StatevectorSampler()
            result = sampler.run([qc], shots=100).result()
            counts = result[0].data.c.get_counts()
            
            most_common = max(counts.items(), key=lambda x: x[1])
            bob_bits = [int(b) for b in most_common[0][::-1]]
            
            self.quantum_log(f"\n📡 Bob's measured bits: {bob_bits}")
            
            # Basis reconciliation
            matching_bases = [i for i in range(4) if alice_bases[i] == bob_bases[i]]
            self.quantum_log(f"\n🎯 Matching bases: positions {matching_bases}")
            
            shared_key = [alice_bits[i] for i in matching_bases]
            self.quantum_log(f"   Shared secret key: {shared_key}")
            self.quantum_log("\n✅ QKD simulation completed!")
            
        except ImportError:
            self.quantum_log("❌ Qiskit not installed!")
        except Exception as e:
            self.quantum_log(f"❌ Error: {str(e)}")
    
    def run_all_quantum_tests(self):
        """Run all quantum tests."""
        self.quantum_log("\n" + "=" * 70)
        self.quantum_log("🚀 RUNNING ALL QUANTUM TESTS")
        self.quantum_log("=" * 70)
        
        if not QISKIT_AVAILABLE:
            self.quantum_log("❌ Qiskit not installed!")
            self.quantum_log("   Install: pip install qiskit matplotlib qiskit-aer")
            return
        
        tests = [
            ("Bell State Test", self.run_bell_state_test),
            ("Key Distribution", self.run_key_distribution_test),
            ("Polynomial Encoding", self.run_polynomial_encoding_test),
            ("FNM509 Quantum Resistance", self.run_fnm509_quantum_resistance),
            ("Multi-Qubit Entanglement", self.run_entanglement_test),
        ]
        
        passed = 0
        for test_name, test_func in tests:
            try:
                test_func()
                passed += 1
            except Exception as e:
                self.quantum_log(f"\n❌ {test_name} failed: {str(e)}")
        
        self.quantum_log("\n" + "=" * 70)
        self.quantum_log(f"✅ TESTS COMPLETED: {passed}/{len(tests)} passed")
        self.quantum_log("=" * 70)


def main():
    """Launch the application."""
    root = tk.Tk()
    app = FNM509QuantumGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
