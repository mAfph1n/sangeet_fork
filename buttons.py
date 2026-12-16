import pygame.mixer as mixer
from tkinter import *
import random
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

# Находит и запускает трек по индексу
def play_by_index(index, song_name, songs_list, status, tracks):
    songs_list.selection_clear(0, "end")
    songs_list.selection_set(index)
    songs_list.activate(index)
    songs_list.see(index)
    play_song(song_name, songs_list, status, tracks)

# Следующий трек по кругу
def play_next(song_name, songs_list, status, tracks):
    if not tracks:
        return
    selection = songs_list.curselection()
    index = selection[0] if selection else -1
    play_by_index((index + 1) % len(tracks), song_name, songs_list, status, tracks)

# Предыдущий трек по кругу
def play_prev(song_name, songs_list, status, tracks):
    if not tracks:
        return
    selection = songs_list.curselection()
    index = selection[0] if selection else 0
    play_by_index((index - 1) % len(tracks), song_name, songs_list, status, tracks)

# Переключает Shuffle/Unshuffle (возвращает tracks, original_tracks)
def toggle_shuffle(songs_list, status, tracks, original_tracks, btn):
    if not tracks:
        status.set("No tracks")
        return tracks, original_tracks
    if btn["text"] == "Shuffle":
        if not original_tracks:
            original_tracks = list(tracks)
        random.shuffle(tracks)
        btn.config(text="Unshuffle")
        status.set("Playlist SHUFFLED")
    else:
        tracks = list(original_tracks)
        btn.config(text="Shuffle")
        status.set("Playlist RESTORED")
    songs_list.delete(0, "end")
    for track in tracks:
        songs_list.insert("end", os.path.basename(track))
    return tracks, original_tracks