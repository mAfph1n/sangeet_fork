# Importing all the necessary modules
from tkinter import filedialog
from buttons import *
from playlist import *
import os

# Creating the master GUI for python music player
root = Tk()
root.geometry("700x220")
root.title("Sangeet")
root.resizable(1, 1)
root.configure(bg="#000000")

# --- StringVar variables (объявляем ДО использования) ---
current_song = StringVar(root, value="Not selected")
song_status = StringVar(root, value="Not Available")

# Глобальные списки
tracks = []
original_tracks = []

# --- song_frame: полоска сверху на всю ширину ---
song_frame = LabelFrame(
    root, text="Current Song", bg="MediumPurple1", width=700, height=30
)
song_frame.place(x=0, y=0)

# --- listbox_frame: слева, широкий, 490×170 ---
listbox_frame = LabelFrame(root, text="Playlist", bg="purple4")
listbox_frame.place(x=0, y=30, width=490, height=170)

# --- button_frame: справа, маленький, 210×170 ---
button_frame = LabelFrame(
    root, text="Control Buttons", bg="purple3", width=210, height=170
)
button_frame.place(x=490, y=30)

# --- Метка статуса: внизу, на всю ширину ---
Label(
    root, textvariable=song_status, bg="snow", font=("Times", 9), justify=LEFT
).place(x=0, y=200, width=700, height=20)

# Playlist ListBox
playlist = Listbox(listbox_frame, font=("Helvetica", 11), selectbackground="snow3")
scroll_bar = Scrollbar(listbox_frame, orient=VERTICAL)
scroll_bar.pack(side=RIGHT, fill=BOTH)
playlist.config(yscrollcommand=scroll_bar.set)
scroll_bar.config(command=playlist.yview)
playlist.pack(fill=BOTH, padx=5, pady=5)

# --- SongFrame Label: название трека по центру ---
song_lbl = Label(
    song_frame, textvariable=current_song, bg="snow3", font=("Times", 12)
)
song_lbl.place(relx=0.5, rely=0.5, anchor="center")

# --- Обработчики ---
def startup_load():
    """Автозагрузка при старте: без диалога."""
    folder = load_last_folder()
    global tracks
    tracks = load_tracks(folder, playlist)
    song_status.set(f"Loaded {len(tracks)} tracks from {os.path.basename(folder)}")


def on_load():
    """Кнопка Load Directory: диалог выбора папки."""
    folder = filedialog.askdirectory(title="Select Folder")
    if not folder:
        return
    save_last_folder(folder)
    global tracks, original_tracks
    tracks = load_tracks(folder, playlist)
    original_tracks = []          # сбросить сохранённый порядок
    song_status.set(f"Loaded {len(tracks)} tracks")


def on_shuffle():
    """Переключает Shuffle/Unshuffle."""
    global tracks, original_tracks
    tracks, original_tracks = toggle_shuffle(
        playlist, song_status, tracks, original_tracks, shuffle_btn
    )


# --- Кнопки: width=6, сдвинуты влево на 2 px для симметрии ---
btn_font = ("Georgia", 10)

# Ряд 1: Prev, Play, Next — y=29
prev_btn = Button(button_frame, text="Prev", bg="snow3", font=btn_font, width=6,
                  command=lambda: play_prev(current_song, playlist, song_status, tracks))
prev_btn.place(x=10, y=29)

play_btn = Button(button_frame, text="Play", bg="snow3", font=btn_font, width=6,
                  command=lambda: play_song(current_song, playlist, song_status, tracks))
play_btn.place(x=78, y=29)

next_btn = Button(button_frame, text="Next", bg="snow3", font=btn_font, width=6,
                  command=lambda: play_next(current_song, playlist, song_status, tracks))
next_btn.place(x=146, y=29)

# Ряд 2: Pause, Resume, Stop — y=69
pause_btn = Button(button_frame, text="Pause", bg="snow3", font=btn_font, width=6,
                   command=lambda: pause_song(song_status))
pause_btn.place(x=10, y=69)

resume_btn = Button(button_frame, text="Resume", bg="snow3", font=btn_font, width=6,
                    command=lambda: resume_song(song_status))
resume_btn.place(x=78, y=69)

stop_btn = Button(button_frame, text="Stop", bg="snow3", font=btn_font, width=6,
                  command=lambda: stop_song(song_status))
stop_btn.place(x=146, y=69)

# 3 ряд
shuffle_btn = Button(button_frame, text="Shuffle", bg="snow3", font=btn_font, width=8,
                     command=on_shuffle)
shuffle_btn.place(x=15, y=109)

load_btn = Button(button_frame, text="Load Directory", bg="snow3", font=btn_font, width=12,
                  command=on_load)
load_btn.place(x=95, y=109)

# --- Автозагрузка + запуск ---
startup_load()
root.update()
root.mainloop()