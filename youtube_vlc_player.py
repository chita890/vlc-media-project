import tkinter as tk
import webbrowser
import os
from pytube import YouTube
import vlc
from tkinter import messagebox

def play_on_youtube():
    url = entry.get().strip()
    if url:
        webbrowser.open(url)   # Open in default browser

def play_on_vlc():
    url = entry.get().strip()
    if url:
        try:
            # Get Downloads folder path
            download_folder = os.path.join(os.path.expanduser("~"), "Downloads")

            yt = YouTube(url)
            stream = yt.streams.get_highest_resolution()
            file_path = stream.download(output_path=download_folder)

            # Notify user
            messagebox.showinfo("Download Complete", f"Video downloaded to:\n{file_path}\n\nNow playing in VLC...")

            # Play in VLC
            instance = vlc.Instance()
            player = instance.media_player_new()
            media = instance.media_new(file_path)
            player.set_media(media)
            player.play()

        except Exception as e:
            messagebox.showerror("Error", str(e))

# Tkinter GUI
root = tk.Tk()
root.title("YouTube Player")
root.geometry("500x200")


label = tk.Label(root, text="Enter YouTube URL:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=50)
entry.pack(pady=5)

btn1 = tk.Button(root, text="▶ Play on YouTube", command=play_on_youtube)
btn1.pack(pady=10)

btn2 = tk.Button(root, text="▶ Play on VLC", command=play_on_vlc)
btn2.pack(pady=10)

root.mainloop()