import numpy as np
import random
from music21 import stream, note, chord, midi
import tkinter as tk
from tkinter import messagebox

# Simple rule-based music generation (no training needed for demo)
C_MAJOR_SCALE = ['C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5']
CHORDS = [['C4', 'E4', 'G4'], ['F4', 'A4', 'C5'],
          ['G4', 'B4', 'D5'], ['A4', 'C5', 'E5']]

def generate_melody(bars=4):
    s = stream.Score()
    part = stream.Part()
    for _ in range(bars):
        for _ in range(4):
            if random.random() > 0.3:
                n = note.Note(random.choice(C_MAJOR_SCALE))
                n.quarterLength = random.choice([0.5, 1.0])
                part.append(n)
            else:
                c = chord.Chord(random.choice(CHORDS))
                c.quarterLength = 1.0
                part.append(c)
    s.append(part)
    return s

def save_music():
    try:
        bars = int(bars_entry.get())
        s = generate_melody(bars)
        filename = "generated_music.mid"
        mf = midi.translate.music21ObjectToMidiFile(s)
        mf.open(filename, 'wb')
        mf.write()
        mf.close()
        messagebox.showinfo("Success", f"MIDI saved as {filename}!\nOpen it with VLC or Windows Media Player.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI
root = tk.Tk()
root.title("🎵 AI Music Generator - CodeAlpha")
root.geometry("400x300")
root.configure(bg="#1a1a2e")

tk.Label(root, text="🎵 AI Music Generator", font=("Arial", 18, "bold"),
         bg="#1a1a2e", fg="#e94560").pack(pady=20)
tk.Label(root, text="Number of Bars:", font=("Arial", 12),
         bg="#1a1a2e", fg="white").pack()

bars_entry = tk.Entry(root, font=("Arial", 14), width=10, justify="center")
bars_entry.insert(0, "4")
bars_entry.pack(pady=10)

tk.Button(root, text="🎼 Generate Music", command=save_music,
          bg="#e94560", fg="white", font=("Arial", 13, "bold"),
          padx=20, pady=10).pack(pady=20)

tk.Label(root, text="Generated MIDI will be saved in the same folder",
         bg="#1a1a2e", fg="#888", font=("Arial", 10)).pack()

root.mainloop()