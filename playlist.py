import os
from tkinter import *
from tkinter import filedialog


def load(listbox):
    os.chdir(filedialog.askdirectory(title="Select Folder"))
    tracks = os.listdir()
    for track in tracks:
        listbox.insert(END, track)
