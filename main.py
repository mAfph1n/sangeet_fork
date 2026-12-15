# Importing all the necessary modules
from buttons import *
from playlist import *


# Creating the master GUI for python music player
root = Tk()
root.geometry("700x220")
root.title("Sangeet")
root.resizable(0, 0)


# All StringVar variables
current_song = StringVar(root, value="Not selected")
song_status = StringVar(root, value="Not Available")


# --- Фреймы ---
song_frame = LabelFrame(root, text="Current Song", bg="MediumPurple1")
song_frame.place(relx=0.0, rely=0.0, relwidth=4 / 7, relheight=0.4)
listbox_frame = LabelFrame(root, text="Playlist", bg="purple4")
listbox_frame.place(relx=4 / 7, rely=0.0, relwidth=3 / 7, relheight=1.0)


# --- Метка статуса (прижата к низу, на всю ширину) ---
Label(
    root, textvariable=song_status, bg="snow", font=("Times", 9), justify=LEFT
).place(relx=0.0, rely=1.0, relwidth=1.0, anchor="sw")


# --- button_frame: фиксированный размер, прижат к низу ---
button_frame = LabelFrame(
    root, text="Control Buttons", bg="purple3", width=400, height=120
)
button_frame.place(relx=0.0, rely=1.0, anchor="sw")


# --- Playlist ListBox ---
playlist = Listbox(listbox_frame, font=("Helvetica", 11), selectbackground="snow3")
scroll_bar = Scrollbar(listbox_frame, orient=VERTICAL)
scroll_bar.pack(side=RIGHT, fill=BOTH)
playlist.config(yscrollcommand=scroll_bar.set)
scroll_bar.config(command=playlist.yview)
playlist.pack(fill=BOTH, padx=5, pady=5)


# --- SongFrame Labels (относительно song_frame) ---
Label(
    song_frame, text="CURRENTLY PLAYING:", bg="snow3", font=("Times", 10, "bold")
).place(relx=0.0125, rely=0.25)

song_lbl = Label(
    song_frame, textvariable=current_song, bg="snow3", font=("Times", 12), width=25
)
song_lbl.place(relx=0.375, rely=0.25)


# --- Обработчик загрузки папки ---
def on_load():
    folder = filedialog.askdirectory(title="Select Folder")
    if not folder:
        return
    save_last_folder(folder)
    global tracks
    tracks = load_tracks(folder, playlist)
    song_status.set(f"Loaded {len(tracks)} tracks")


# --- Кнопки в button_frame (фиксированные, как в оригинале) ---
pause_btn = Button(
    button_frame,
    text="Pause",
    bg="snow3",
    font=("Georgia", 13),
    width=7,
    command=lambda: pause_song(song_status),
)
pause_btn.place(x=15, y=10)

stop_btn = Button(
    button_frame,
    text="Stop",
    bg="snow3",
    font=("Georgia", 13),
    width=7,
    command=lambda: stop_song(song_status),
)
stop_btn.place(x=105, y=10)

play_btn = Button(
    button_frame,
    text="Play",
    bg="snow3",
    font=("Georgia", 13),
    width=7,
    command=lambda: play_song(current_song, playlist, song_status, tracks),
)
play_btn.place(x=195, y=10)

resume_btn = Button(
    button_frame,
    text="Resume",
    bg="snow3",
    font=("Georgia", 13),
    width=7,
    command=lambda: resume_song(song_status),
)
resume_btn.place(x=285, y=10)


load_btn = Button(
    button_frame,
    text="Load Directory",
    bg="snow3",
    font=("Georgia", 13),
    width=35,
    command=on_load
)
load_btn.place(x=10, y=55)


# --- Автозагрузка последней/дефолтной папки при старте ---
folder = load_last_folder()
tracks = load_tracks(folder, playlist)
song_status.set(f"Loaded {len(tracks)} tracks from {os.path.basename(folder)}")


# Finalizing the GUI
root.update()
root.mainloop()