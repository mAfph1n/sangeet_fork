import os
from tkinter import *
from tkinter import filedialog
import json
from buttons import play_song


# Папка по умолчанию — "music" рядом с проектом
DEFAULT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music")

# Файл настроек для запоминания последней папки
SETTINGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.json")

# Поддерживаемые расширения
AUDIO_EXTENSIONS = (".mp3", ".wav", ".ogg", ".flac", ".m4a")

# Создает дефолтную папку с музыкой
def ensure_default_dir() -> str:
    os.makedirs(DEFAULT_DIR, exist_ok=True)
    return DEFAULT_DIR

# Сканирует папку и записывает музыку в лист
def scan_directory(folder: str) -> list[str]:
    if not os.path.isdir(folder):
        return []
    tracks = []
    for name in os.listdir(folder):
        if name.lower().endswith(AUDIO_EXTENSIONS):
            tracks.append(os.path.join(folder, name))
    return sorted(tracks)

# возвращает список путей всех треков в папке
def load_tracks(folder: str, listbox) -> list[str]:
    listbox.delete(0, "end")
    tracks = scan_directory(folder)
    for track in tracks:
        listbox.insert("end", os.path.basename(track))
    return tracks

# Возвращает последнюю выбранную папку или папку по умолчанию
def load_last_folder() -> str:
    if os.path.isfile(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            folder = data.get("last_folder")
            if folder and os.path.isdir(folder):
                return folder
        except (json.JSONDecodeError, OSError):
            pass
    return ensure_default_dir()

# Сохраняет выбранную папку в settings.json
def save_last_folder(folder: str) -> None:
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump({"last_folder": folder}, f, ensure_ascii=False, indent=2)
    except OSError:
        pass

# Запускает следующий трек по кругу
def play_next(song_name, songs_list, status, tracks):
    if not tracks:
        return
    selection = songs_list.curselection()
    index = selection[0] if selection else -1
    next_index = (index + 1) % len(tracks) 
    songs_list.selection_clear(0, "end")
    songs_list.selection_set(next_index)
    songs_list.activate(next_index)
    play_song(song_name, songs_list, status, tracks)

