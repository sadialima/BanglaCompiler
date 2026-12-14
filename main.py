from gui.app import BanglaScriptGUI
import tkinter as tk


def start_gui():
    root = tk.Tk()
    BanglaScriptGUI(root)
    root.mainloop()


if __name__ == "__main__":
    start_gui()