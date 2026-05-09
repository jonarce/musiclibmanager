import tkinter as tk
import tkinter.ttk as ttk
from tkinter import filedialog

# Class for creating a new window
class IntegrityParanoid:
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Integrity Paranoid")
        self.geometry("250x350")

        tk.Label(self, text="This is a new window").pack(pady=20)
# Create and place widgets
source_button = tk.Button(self, text="Select Source Directory", command=select_source)
source_button.pack()

source_label = tk.Label(self, text="")
source_label.pack()

dest_button = tk.Button(self, text="Select Destination Directory", command=select_destination)
dest_button.pack()

dest_label = tk.Label(self, text="")
dest_label.pack()

copy_button = tk.Button(self, text="Copy Files", command=copy_files)
copy_button.pack()

result_label = tk.Label(self, text="")
result_label.pack()

# Start the GUI event loop
#root.mainloop()