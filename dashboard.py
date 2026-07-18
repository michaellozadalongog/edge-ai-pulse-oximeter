import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import threading

class OximeterDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Edge AI Processing Hub")
        self.root.geometry("450x250")
        self.root.configure(bg="#11111b")
        
        lbl_title = tk.Label(root, text="Edge AI Signal Processor", font=("Helvetica", 14, "bold"), fg="#cdd6f4", bg="#11111b")
        lbl_title.pack(pady=20)
        
        lbl_desc = tk.Label(root, text="Real-Time Face Tracking Photoplethysmography Suite", font=("Helvetica", 10), fg="#a6adc8", bg="#11111b")
        lbl_desc.pack(pady=5)
        
        self.btn_launch = tk.Button(root, text="Launch Camera Oximeter", font=("Helvetica", 11, "bold"), bg="#a6e3a1", fg="black", width=25, height=2, command=self.start_engine)
        self.btn_launch.pack(pady=25)

    def start_engine(self):
        def run():
            try:
                python_bin = sys.executable
                subprocess.run([python_bin, "app.py"])
            except Exception as e:
                messagebox.showerror("Runtime Error", f"Failed to execute application: {str(e)}")
        threading.Thread(target=run, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = OximeterDashboard(root)
    root.mainloop()
