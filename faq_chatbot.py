import tkinter as tk
from tkinter import scrolledtext
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

nltk.download('punkt')

# ---- Your FAQ Data ----
faq_data = {
    "What is CodeAlpha?": "CodeAlpha is a leading software development company focused on emerging technologies.",
    "How do I submit my task?": "Submit your completed task using the Submission Form shared in your WhatsApp group.",
    "What is the internship duration?": "The internship duration is mentioned in your offer letter.",
    "How many tasks do I need to complete?": "You must complete at least 2 or 3 out of the 4 given tasks.",
    "Will I get a certificate?": "Yes, you will receive a QR-verified completion certificate.",
    "What is the GitHub repo name?": "Name your repository CodeAlpha_ProjectName as instructed.",
    "Do I need to post on LinkedIn?": "Yes, share your internship status tagging @CodeAlpha on LinkedIn.",
    "What if I submit only one task?": "Submitting only one task is considered incomplete and no certificate will be issued.",
    "How can I contact CodeAlpha?": "Email: services@codealpha.tech or WhatsApp: +91 9336576683",
}

questions = list(faq_data.keys())
answers = list(faq_data.values())

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

def get_answer(user_input):
    user_vec = vectorizer.transform([user_input])
    similarities = cosine_similarity(user_vec, question_vectors)
    best_idx = np.argmax(similarities)
    if similarities[0][best_idx] < 0.1:
        return "Sorry, I don't have an answer for that. Please contact CodeAlpha support."
    return answers[best_idx]

def send_message():
    user_msg = user_input.get().strip()
    if not user_msg:
        return
    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, f"You: {user_msg}\n", "user")
    response = get_answer(user_msg)
    chat_box.insert(tk.END, f"Bot: {response}\n\n", "bot")
    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)
    user_input.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("FAQ Chatbot - CodeAlpha")
root.geometry("600x500")
root.configure(bg="#1e1e2e")

tk.Label(root, text="🤖 FAQ Chatbot", font=("Arial", 16, "bold"),
         bg="#1e1e2e", fg="white").pack(pady=10)

chat_box = scrolledtext.ScrolledText(root, state=tk.DISABLED,
            height=20, font=("Arial", 11), bg="#2a2a3e", fg="white")
chat_box.tag_config("user", foreground="#4fc3f7")
chat_box.tag_config("bot", foreground="#a5d6a7")
chat_box.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

bottom = tk.Frame(root, bg="#1e1e2e")
bottom.pack(fill=tk.X, padx=10, pady=5)

user_input = tk.Entry(bottom, font=("Arial", 12), bg="#3a3a4e", fg="white")
user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
user_input.bind("<Return>", lambda e: send_message())

tk.Button(bottom, text="Send", command=send_message,
          bg="#4CAF50", fg="white", font=("Arial", 11, "bold")).pack(side=tk.RIGHT)

root.mainloop()