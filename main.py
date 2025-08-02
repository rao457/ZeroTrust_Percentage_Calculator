import tkinter as tk
from gui import PercentageCounterGUI

def main():
    root = tk.Tk()
    app = PercentageCounterGUI(root)
    root.mainloop()
    
if __name__ == "__main__":
    main()