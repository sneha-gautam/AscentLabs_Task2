
import customtkinter as ctk
import random
from pathlib import Path

ctk.set_appearance_mode("dark")

file = Path(__file__).with_name("playlist.txt")
songs = file.read_text(encoding="utf-8").splitlines() if file.exists() else []


def save():
    file.write_text("\n".join(songs), encoding="utf-8")
    show()

    print(f"\nMy Playlist ({len(songs)} songs):")
    for i, song in enumerate(songs, 1):
        print(f"{i}. {song}")


def add():
    song = entry.get().strip()

    if song and song.lower() not in [s.lower() for s in songs]:
        songs.append(song)
        entry.delete(0, "end")
        print("\nSong added:", song)
        save()
        status.configure(text="Song added!")
    else:
        status.configure(text="Empty or duplicate song!")


def remove(song):
    songs.remove(song)
    print("\nSong removed:", song)
    save()
    status.configure(text="Song removed!")


def shuffle():
    random.shuffle(songs)
    print("\nPlaylist shuffled!")
    save()
    status.configure(text="Playlist shuffled!")


def sort():
    songs.sort(key=str.lower)
    print("\nPlaylist sorted A-Z!")
    save()
    status.configure(text="Playlist sorted!")


# Popup window
def popup(title, message):
    win = ctk.CTkToplevel(app)
    win.title("VIBE")
    win.geometry("380x260")
    win.resizable(False, False)
    win.configure(fg_color="#181818")
    win.transient(app)
    win.grab_set()

    ctk.CTkLabel(win, text="♫",
                 font=("Arial", 42),
                 text_color="#1ED760").pack(pady=(20, 5))

    ctk.CTkLabel(win, text=title,
                 font=("Arial", 24, "bold")).pack()

    ctk.CTkLabel(win, text=message,
                 font=("Arial", 15),
                 wraplength=330).pack(pady=15)

    ctk.CTkButton(win, text="Awesome!",
                  fg_color="#1ED760",
                  hover_color="#16B950",
                  text_color="black",
                  height=38,
                  corner_radius=20,
                  command=win.destroy).pack(pady=5)


def longest():
    if songs:
        song = max(songs, key=len)

        print("\nLongest title:", song)
        print("Characters:", len(song))

        popup("Longest Title", f"{song}\n{len(song)} characters")
    else:
        popup("Empty Playlist", "Add some songs first!")


def show():
    for widget in song_box.winfo_children():
        widget.destroy()

    count.configure(text=f"My Playlist · {len(songs)} songs")

    for i, song in enumerate(songs, 1):
        if search.get().lower() in song.lower():

            row = ctk.CTkFrame(song_box, fg_color="#202020")
            row.pack(fill="x", pady=4)

            ctk.CTkLabel(row, text=f"{i:02}     ♫  {song}",
                         font=("Arial", 15),
                         anchor="w").pack(side="left", padx=12, pady=8)

            ctk.CTkButton(row, text="✕", width=38,
                          height=32,
                          fg_color="#303030",
                          hover_color="#993333",
                          command=lambda s=song: remove(s)
                          ).pack(side="right", padx=8)


# Main window
app = ctk.CTk()
app.title("VIBE | Playlist Organizer")
app.geometry("1000x700")
app.minsize(850, 600)
app.configure(fg_color="#121212")


# Sidebar
side = ctk.CTkFrame(app, width=200, fg_color="#090909")
side.pack(side="left", fill="y")
side.pack_propagate(False)

ctk.CTkLabel(side, text="♫ vibe.",
             font=("Arial", 30, "bold"),
             text_color="#1ED760"
             ).pack(anchor="w", padx=20, pady=(30, 5))

ctk.CTkLabel(side, text="Your music. Your mood.",
             text_color="gray").pack(anchor="w", padx=20)

ctk.CTkLabel(side, text="Your Library",
             font=("Arial", 18, "bold")
             ).pack(anchor="w", padx=20, pady=(50, 10))

ctk.CTkLabel(side, text="♫ My Playlist"
             ).pack(anchor="w", padx=20)

ctk.CTkLabel(side, text="VIBE v1.0\nDeveloped by Sneha Gautam",
             text_color="gray").pack(side="bottom", pady=25)


# Main section
main = ctk.CTkFrame(app, fg_color="transparent")
main.pack(fill="both", expand=True, padx=25, pady=25)


# Updated banner
banner = ctk.CTkFrame(main, fg_color="#204D34", corner_radius=18)
banner.pack(fill="x")

ctk.CTkLabel(banner, text="YOUR PERSONAL PLAYLIST",
             font=("Arial", 12),
             text_color="#B7D6C1"
             ).pack(anchor="w", padx=25, pady=(20, 0))

ctk.CTkLabel(banner, text="My Vibes.",
             font=("Arial", 48, "bold"),
             text_color="white"
             ).pack(anchor="w", padx=25)

ctk.CTkLabel(banner, text="All your favourites, in one place.",
             font=("Arial", 14),
             text_color="#D1E5D8"
             ).pack(anchor="w", padx=25, pady=(0, 20))


# Add song
add_box = ctk.CTkFrame(main, fg_color="transparent")
add_box.pack(fill="x", pady=15)

entry = ctk.CTkEntry(add_box, height=48,
                     corner_radius=12,
                     placeholder_text="Enter your favourite song...")
entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

ctk.CTkButton(add_box, text="+ Add Song",
              command=add,
              fg_color="#1ED760",
              hover_color="#16B950",
              text_color="black",
              font=("Arial", 16, "bold"),
              width=150,
              height=48,
              corner_radius=24).pack(side="right")

entry.bind("<Return>", lambda e: add())


# Playlist buttons
controls = ctk.CTkFrame(main, fg_color="transparent")
controls.pack(fill="x", pady=5)

buttons = [
    ("🔀  Shuffle", shuffle, "#214E35", "#317A4C"),
    ("↕  Sort A-Z", sort, "#30364A", "#465475"),
    ("🏆  Longest Title", longest, "#483D25", "#705B32")
]

for name, action, color, hover in buttons:

    ctk.CTkButton(controls,
                  text=name,
                  command=action,
                  fg_color=color,
                  hover_color=hover,
                  corner_radius=16,
                  font=("Arial", 16, "bold"),
                  height=65,
                  width=140
                  ).pack(side="left", fill="x", expand=True, padx=5)


# Playlist
count = ctk.CTkLabel(main, text="",
                     font=("Arial", 22, "bold"))
count.pack(anchor="w", pady=(20, 10))

search = ctk.CTkEntry(main, height=38,
                      placeholder_text="Find a song...")
search.pack(fill="x")
search.bind("<KeyRelease>", lambda e: show())

song_box = ctk.CTkScrollableFrame(main, fg_color="#181818")
song_box.pack(fill="both", expand=True, pady=10)

status = ctk.CTkLabel(main, text="Ready!",
                      text_color="#1ED760")
status.pack(anchor="w")

show()
app.mainloop()
