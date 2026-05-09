import sys
import tkinter as tk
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


class integrityParanoid:
     def button_source_clicked():
         print("Button Source clicked!")
     def button_dest_clicked():
         print("Button Destination clicked!")

    # This class configures and populates the toplevel window.
     def __init__(self, master=None):
        tk.Toplevel.__init__(self, master)
    
        self.geometry("600x239+651+200")
        self.minsize(1, 1)
        self.maxsize(1905, 1050)
        self.resizable(1,  1)
        self.title("Verify Integrity (Paranoid Mode)")


        self.TLabelframe_Source = ttk.Labelframe(self.top)
        self.TLabelframe_Source.place(relx=0.0, rely=0.0, relheight=0.326, relwidth=1.0)
        self.TLabelframe_Source.configure(relief='')
        self.TLabelframe_Source.configure(text='''Source Directory''')

        self.TEntry_source = ttk.Entry(self.TLabelframe_Source)
        self.TEntry_source.place(relx=0.033, rely=0.513, relheight=0.269, relwidth=0.807, bordermode='ignore')
        self.TEntry_source.configure(exportselection="0")
        self.TEntry_source.configure(takefocus="")
        self.TEntry_source.configure(cursor="xterm")

        self.TButton_source = ttk.Button(self.TLabelframe_Source, command=self.button_source_clicked)
        self.TButton_source.place(relx=0.85, rely=0.513, height=28, width=83, bordermode='ignore')
        self.TButton_source.configure(takefocus="")
        self.TButton_source.configure(text='''source''')
        self.TButton_source.configure(compound='left')

        self.TLabelframe_dest = ttk.Labelframe(self.top)
        self.TLabelframe_dest.place(relx=0.0, rely=0.335, relheight=0.31
        , relwidth=1.0)
        self.TLabelframe_dest.configure(relief='')
        self.TLabelframe_dest.configure(text='''Destination Directory''')

        self.TEntry_dest = ttk.Entry(self.TLabelframe_dest)
        self.TEntry_dest.place(relx=0.033, rely=0.541, relheight=0.284, relwidth=0.807, bordermode='ignore')
        self.TEntry_dest.configure(exportselection="0")
        self.TEntry_dest.configure(takefocus="")
        self.TEntry_dest.configure(cursor="xterm")

        self.TButton_dest = ttk.Button(self.TLabelframe_dest, command=self.button_dest_clicked)
        self.TButton_dest.place(relx=0.85, rely=0.473, height=28, width=83, bordermode='ignore')
        self.TButton_dest.configure(takefocus="")
        self.TButton_dest.configure(text='''destination''')
        self.TButton_dest.configure(compound='left')

        self.TButton_verify = ttk.Button(self.top)
        self.TButton_verify.place(relx=0.433, rely=0.711, height=28, width=83)
        self.TButton_verify.configure(takefocus="")
        self.TButton_verify.configure(text='''verify''')
        self.TButton_verify.configure(compound='left')

        self.TProgressbar = ttk.Progressbar(self.top)
        self.TProgressbar.place(relx=0.017, rely=0.879, relwidth=0.967, relheight=0.0, height=19)
        self.TProgressbar.configure(length="580")

