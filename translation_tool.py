import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

LANGUAGES = {
    "English": "en", "Hindi": "hi", "French": "fr",
    "Spanish": "es", "German": "de", "Arabic": "ar",
    "Chinese": "zh-CN", "Japanese": "ja", "Urdu": "ur"
}

def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    src = LANGUAGES[src_lang.get()]
    tgt = LANGUAGES[tgt_lang.get()]
    if not text:
        messagebox.showwarning("Warning", "Enter text to translate!")
        return
    translated = GoogleTranslator(source=src, target=tgt).translate(text)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, translated)

def copy_output():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", tk.END))
    messagebox.showinfo("Copied", "Translation copied!")

root = tk.Tk()
root.title("Language Translator - CodeAlpha")
root.geometry("600x500")
root.configure(bg="#f0f4f8")

tk.Label(root, text="Language Translator",
         font=("Arial", 18, "bold"), bg="#f0f4f8").pack(pady=10)

frame = tk.Frame(root, bg="#f0f4f8")
frame.pack()

tk.Label(frame, text="Source:", bg="#f0f4f8").grid(row=0, column=0)
src_lang = ttk.Combobox(frame, values=list(LANGUAGES.keys()), width=15)
src_lang.set("English")
src_lang.grid(row=0, column=1, padx=10)

tk.Label(frame, text="Target:", bg="#f0f4f8").grid(row=0, column=2)
tgt_lang = ttk.Combobox(frame, values=list(LANGUAGES.keys()), width=15)
tgt_lang.set("Urdu")
tgt_lang.grid(row=0, column=3, padx=10)

tk.Label(root, text="Input Text:", bg="#f0f4f8").pack()
input_text = tk.Text(root, height=6, width=65, font=("Arial", 11))
input_text.pack(pady=5)

tk.Button(root, text="Translate", command=translate_text,
          bg="#4CAF50", fg="white",
          font=("Arial", 12, "bold"), padx=20).pack(pady=5)

tk.Label(root, text="Translated Text:", bg="#f0f4f8").pack()
output_text = tk.Text(root, height=6, width=65, font=("Arial", 11))
output_text.pack(pady=5)

tk.Button(root, text="Copy", command=copy_output,
          bg="#2196F3", fg="white").pack()

root.mainloop()