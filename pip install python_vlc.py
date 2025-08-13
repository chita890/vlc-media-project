import tkinter as tk
def play_video():
    url = entry.get()
    if url:
        try:
            yt = YouTube(url)  
            stream = yt.streams.get_highest_resolution()  
            video_url = stream.url  

            # VLC media player setup
            instance = vlc.Instance()
            media = instance.media_new(video_url)
            player = instance.media_player_new()
            player.set_media(media)

        except Exception as e:
            print("Error:", e)

    # Tkinter GUI SETUP
root = tk.Tk()
root.title("YouTube to VLC Player")
root.geometry("400x200")

label = tk.Label(root, text="Enter YouTube URL:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=50)
entry.pack(pady=5)

button = tk.Button(root, text="▶ Play Video", command=play_video)
button.pack(pady=20)

root.mainloop()