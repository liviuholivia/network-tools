"""Subnet calculator with a simple GUI - by Liviu Holivia.
Run: python subnet_gui.py
"""
import tkinter as tk
from subnet_calculator import describe

def calculate():
    try:
        result = describe(entry.get().strip())
        text = "\n".join(f"{k}: {v}" for k, v in result.items())
    except Exception:
        text = "Invalid address. Example: 192.168.1.10/24"
    output.config(text=text)

root = tk.Tk()
root.title("Subnet Calculator")
root.geometry("360x420")
tk.Label(root, text="IP / CIDR:", font=("Arial", 12)).pack(pady=8)
entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.insert(0, "192.168.1.10/24")
entry.pack(pady=4)
tk.Button(root, text="Calculate", font=("Arial", 12, "bold"), command=calculate).pack(pady=10)
output = tk.Label(root, font=("Consolas", 12), justify="left")
output.pack(pady=8)
calculate()
root.mainloop()
