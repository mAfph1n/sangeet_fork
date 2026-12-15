import pygame.mixer as mixer
from tkinter import *
from tkinter import filedialog
import os


# Initializing the mixer
mixer.init()


# Play, Stop, Load and Pause & Resume functions
def play_song(song_name, songs_list, status, tracks):
    selection = songs_list.curselection()
    if not selection:
        status.set("No song selected")
        return

    index = selection[0]
    if index >= len(tracks):
        status.set("Track not found")
        return
    song_name.set(songs_list.get(index))
    mixer.music.load(tracks[index])
    mixer.music.play()
    status.set("Song PLAYING")


def stop_song(status: StringVar):
    mixer.music.stop()
    status.set("Song STOPPED")


def pause_song(status: StringVar):
    mixer.music.pause()
    status.set("Song PAUSED")


def resume_song(status: StringVar):
    mixer.music.unpause()
    status.set("Song RESUMED")


