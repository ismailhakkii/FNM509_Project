"""
Simple test to identify the color issue
"""

import tkinter as tk
import traceback

try:
    import sys
    import os
    sys.path.insert(0, os.path.abspath('.'))
    
    from src.gui.quantum_gui import FNM509QuantumGUI
    
    root = tk.Tk()
    app = FNM509QuantumGUI(root)
    root.mainloop()

except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()
