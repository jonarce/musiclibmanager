import sys
import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import tkinter.ttk as ttk
import os.path
_location = os.path.dirname(__file__)

#import GUI_paranoid_support
_bgcolor='#d9d9d9'
_fgcolor='#000000'
_tabfg1='black'
_tabfg2='white'
_bgmode='light'
_tabbg1='#d9d9d9'
_tabbg2='gray40'


class LibMgmt:
     def button_adddir_clicked():
         print("Button AddDir clicked!")
     def button_clear_clicked():
         print("Button Clear clicked!")

    # This class configures and populates the toplevel window.
     def __init__(self, master=None, mode='create'):
        self.mode = mode
        new_window = tk.Toplevel()
        new_window.geometry("400x300")
        new_window.title('Library ' + mode)

        # grid 3x2
        new_window.rowconfigure(0, weight=1)
        new_window.rowconfigure(1, weight=1)
        new_window.rowconfigure(2, weight=1)
        new_window.rowconfigure(3,  weight=1)
        new_window.columnconfigure(0, weight=1)
        new_window.columnconfigure(1, weight=1)
        new_window.columnconfigure(2, weight=1)

        # Library name
        label = ttk.Label(new_window, text="Lib.Name:")
        label.grid(column=0, row=0)

        entry_libname = ttk.Entry(new_window)
        entry_libname.grid(column=1, row=0, columnspan=2)

        scrolledtext_libdef = ScrolledText(new_window,wrap=tk.WORD,width=40,height=8)
        scrolledtext_libdef.grid(column=0,row=1,columnspan=2,rowspan=2,pady=5, padx=5)
        
        # buttons
        button_adddir = ttk.Button(new_window, text='Add Dir', command=button_adddir_clicked)
        button_adddir.grid(column=0, row=3)
        button_cleardir = ttk.Button(new_window, text='Clear', command=button_clear_clicked)
        button_adddir.grid(column=2, row=3)

#        self.TProgressbar = ttk.Progressbar(self.top)
#        self.TProgressbar.place(relx=0.017, rely=0.879, relwidth=0.967, relheight=0.0, height=19)
#        self.TProgressbar.configure(length="580")

