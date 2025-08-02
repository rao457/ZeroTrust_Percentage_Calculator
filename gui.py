import tkinter as tk
from tkinter import messagebox
from counter import Counter
from tkinter.ttk import Progressbar


class PercentageCounterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Percentage Counter")
        self.count = Counter()
        # Labels and Entry widgets
        tk.Label(root, text = "Total Marks: ").grid(row=0, column=0, pady=5)
        tk.Label(root, text="Obtained Marks: ").grid(row=1, column=0, pady=5)
        
        self.total_entry = tk.Entry(root)
        self.total_entry.grid(row=0, column=1, pady=5)
        
        self.obtained_entry = tk.Entry(root)
        self.obtained_entry.grid(row=1, column=1, pady=5)
        
        # Result box
        self.result_label = tk.Label(root, text="", fg = "blue", font=("Arial", 12, "bold"))
        self.result_label.grid(row=3, columnspan=2, pady=10)
        # Button to calculate
        tk.Button(root, text="Calculate Percentage", command= self.calculate).grid(row=2, columnspan=2, pady=10)
        
        # Progressbar 
        self.progress = Progressbar(root, orient='horizontal', length=200, mode='determinate')
        self.progress.grid(row=4, columnspan=2, pady=10)
    def calculate(self):
        total = self.total_entry.get()
        obtained = self.obtained_entry.get()
        success, result = self.count.counter(total, obtained)
        
        if success:
            percent = float(result.split(":")[1].strip().replace("%", ""))
            self.progress['value'] = percent
            self.result_label.config(text=result, fg='green' if percent >= 50 else "red")
        else:
            self.progress['value'] = 0
            self.result_label.config(text=result, fg="red")