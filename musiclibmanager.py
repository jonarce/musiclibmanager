#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Filename: musiclibmanager.py
# Author: Jon Arce (jon.arce@gmail.com)
# Date: 2025-08-21
# Description: GUI to manage all musiclibrary functionality.
#

# Import the required libraries
import tkinter as tk
# ttk - tkinter modern widgets (will replace classic ones)
from tkinter import ttk
from tkinter import filedialog

# Import customtkinter module
import customtkinter as ctk
# import CTKMenuBar module
from CTkMenuBar import *

# Python Image Library (pillow)
# sudo apt install python3-pil.imagetk
from PIL import Image, ImageTk


# ini file reader
import configparser
import subprocess
# create log files
import logging
# support for SQLite3 database
import sqlite3
import fnmatch, os
import hashlib

# Classes for each menu item
from module_Paranoid import integrityParanoid
# Class contaning all Library code
from module_Libs import LibMgmt


def get_sha256_hash(file_path):
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_sha256.update(chunk)
    return hash_sha256.hexdigest()

# fileNewItem
def addNewMusic():
    print('newAddMusic')
    # Perform new add music tasks here

# fileQuit
def fileQuit():
    logger.info('Music Library Manager ended.')
    root.Close()

# integrityVerify
def integrityVerify():
    logger.info('Integrity verifier started.')
    # Perform integrity verification tasks here
    logger.info('Integrity verifier ended.')

def string_to_hex(input_string):
    # First, encode the string to bytes
    bytes_data = input_string.encode('utf-8')

    # Then, convert bytes to hex
    hex_data = bytes_data.hex()

    return hex_data

# integrityParanoid will calculate the checksum of each music file 
# and compare it to the stored checksum (inside an sqlite database)
def menu_integrityChecksum():
    # read configuration ini file
    config = configparser.ConfigParser()
    config.read('musiclibmanager.ini')

    # set logging
    logger = logging.getLogger(__name__)
    #logging.basicConfig(filename='example.log', encoding='utf-8', level=logging.DEBUG)
    logging.basicConfig(filename=config['APP']['logfile'], 
                        format='%(asctime)s - %(levelname)s - %(message)s', 
                        level=logging.DEBUG)
    logger.info('Integrity Calc-Checksum started.')

    child_window = tk.Toplevel()
    canvas = tk.Canvas(child_window, height=500, width=600)
    canvas.pack()

    libpath = config['LIBRARY']['location']
    #libpath = filedialog.askopenfilename(title="Select Library Directory", filetype=(('text files''*.txt'),('all files','*.*')))
    libpath = filedialog.askdirectory()
    ttk.Label(child_window, text=libpath, font=13).pack()
    logger.debug(f"Library path: {libpath}")
    # include cover images in the checksum calculation
    if config['COVER']['imagenames']:
        scanfiletypes = config['LIBRARY']['filetypes'] + ','+ config['COVER']['imagenames']
    else:
        scanfiletypes = config['LIBRARY']['filetypes']
    logger.debug(f"Library file types: {scanfiletypes}")
    checksumtype = config['LIBRARY']['checksumtype']
    logger.debug(f"Library checksum type: {checksumtype}")

    sqliteConnection = sqlite3.connect('./data/paranoid.db')
    cursor = sqliteConnection.cursor()

    # create checksum table if not exists
    cursor.execute(config['LIBRARY']['checksumtable'])
    cursor.connection.commit()
    
    #  erase all previous records (SQLite does not have TRUNCATE TABLE command)
    cursor.execute("DELETE FROM checksum;")
    cursor.connection.commit()

    # check all files in the library
    for root, dirnames, filenames in os.walk(libpath):
        for extensions in scanfiletypes.split(','):
            for filename in fnmatch.filter(filenames, extensions):
                logger.debug(os.path.join(root, filename))
                # calculate checksum
                chksum=get_sha256_hash(os.path.join(root, filename))
                error=False

                if error is None or not str(error).strip():
                    logger.error(f"Checksum error: {error}")
                else:
                    logger.debug(f"Checksum: {chksum}")
                    cursor.execute("INSERT INTO checksum (libpath,file,chksumtype,chksum) VALUES (?, ?, ?, ?)",
                                   (libpath, os.path.join(root, filename), checksumtype,chksum))
                    cursor.connection.commit()

    sqliteConnection.close()
    logger.debug("Integrity check completed.")

##################
# MENU handlers
##################
def menu_libCreate():
    Lib_Create = LibMgmt()
    # Perform library Create task here

def menu_libUpdate():
    Lib_Create = LibMgmt('create')
    # Perform library Update task here

def menu_integrityParanoid():
    global paranoid_window
    paranoid_window = integrityParanoid()

def menu_integrityTest():
    global test_window
    test_window = integrityTest()

##################
# main #
##################
if __name__ == '__main__':
    # read configuration ini file
    config = configparser.ConfigParser()
    config.read('musiclibmanager.ini')

    # Initialize the application 
    root = ctk.CTk()
    #root.geometry("1525x1017")
    root.geometry("762x508")
    root.title('Music Library Manager')
    

    # background image
    #bg = ctk.PhotoImage(file = "bg_music.png")

    # Show image using label
    #labelbg = ctk.Label( root, image = bg)
    #labelbg.place(x = 0, y = 0)

    # background_image
    #ImageTk_image = ImageTk.PhotoImage()

    # Show image using label
    bg_image = ctk.CTkImage(light_image=Image.open("bg_music.png"),
                                  dark_image=Image.open("bg_music.png"),
                                  size=(1525, 1017))

    # display image with a CTkLabel
    labelbg = ctk.CTkLabel(root, image=bg_image, text="")  
    
    #labelbg = ctk.CTkLabel( root, image = bg_image)
    labelbg.place(x = 0, y = 0)

    # set logging
    logger = logging.getLogger(__name__)
    #logging.basicConfig(filename='example.log', encoding='utf-8', level=logging.DEBUG)
    logging.basicConfig(filename=config['APP']['logfile'], 
                        format='%(asctime)s - %(levelname)s - %(message)s', 
                        level=logging.DEBUG)
    logger.info('Music Library Manager started')

    # add the menubar (CTK version)
    menubar = CTkMenuBar(master=root)
    root.config(menu=menubar)
    menu_file = menubar.add_cascade("File")
    # A data set is a collection of related data organized in a structured format
    menu_lib = menubar.add_cascade("Libraries")
    menu_utility = menubar.add_cascade("Utilities")

    # add a menu item to the menu
    menu_file1 = CustomDropdownMenu(widget=menu_file)
    menu_file1.add_option(option="Exit", command=root.destroy)

    # Libs / Create /update
    menu_lib1 = CustomDropdownMenu(widget=menu_lib)
    menu_lib1.add_option(option="Create", command=menu_libCreate)
    menu_lib1.add_option(option="Update", command=menu_libUpdate)



    # menu_integrity2 = CustomDropdownMenu(widget=menu_integrityTest)
    # menu_integrity2.add_option(option='Integrity [checksum]', command=menu_datasetParanoid)

    # menu_integrity3 = CustomDropdownMenu(widget=menu_integrity)
    # menu_integrity3.add_option(option="Test", command=menu_integrityTest)

    # https://github.com/Akascape/CTkMenuBar/blob/main/example_menubar.py
    
    # utility
    menu_utility1 = CustomDropdownMenu(widget=menu_utility)
    menu_utility1.add_option(option="Dynamic Range", command=lambda: print("menu_integrityChecksum"))

    # Start the event loop 
    root.mainloop()

# End of musiclibmanager.py