import tkinter as tk
from tkinter import messagebox
import random


class TebakAngkaGame:
    def __init__(self, root):
        self.root = root
        
        self.root.title("Tebak Angka by Bastian")
        self.root.geometry("650x500")
        self.root.configure(bg="#898181")
        self.root.resizable(False, False)
        
        self.setup_ui()
        self.reset_game()

    def setup_ui(self):
        title_label = tk.Label(
            self.root,
            text="Game Tebak Angka dari 1 sampai 1000",
            font=("Arial", 16, "bold"),
            bg="#898181",
            fg="#ffffff",
            pady=20
        )
        title_label.pack()

        description_label = tk.Label(
            self.root,
            text="- Tujuanmu adalah menebak angka rahasia dengan percobaan sedikit mungkin!",
            font=("Arial", 10),
            bg="#898181",
            fg="#ffffff",
            pady=5,
            wraplength=400
        )

        description_label2 = tk.Label(
            self.root,
            text="- Tiap tebakanmu akan memberikan petunjuk apakah angka rahasia lebih besar atau lebih kecil.",
            font=("Arial", 10),
            bg="#898181",
            fg="#ffffff",
            pady=5,
            wraplength=400
        )
        self.range_label = tk.Label(
            self.root,
            text="Masukkan angka antara 1 dan 1000:",
            font=("Arial", 12),
            bg="#898181",
            fg="#ffffff",
            pady=10
        )

        description_label.pack()
        description_label2.pack()
        self.range_label.pack()

        input_frame = tk.Frame(self.root, bg="#898181")
        input_frame.pack(pady=10)

        self.input_entry = tk.Entry(
            input_frame,
            font=("Arial", 14),
            width=20,
            justify="center",
            relief=tk.SOLID,
            bd=2
        )
        self.input_entry.pack()
        self.input_entry.bind("<Return>", lambda e: self.check_guess())

        self.result_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 14, "bold"),
            bg="#898181",
            fg="#dfa86a",
            pady=15,
            wraplength=400
        )
        self.result_label.pack()

        self.attempts_label = tk.Label(
            self.root,
            text="Percobaan: 0",
            font=("Arial", 11),
            bg="#898181",
            fg="#ffffff",
            pady=5
        )
        self.attempts_label.pack()

        button_frame = tk.Frame(self.root, bg="#898181")
        button_frame.pack(pady=15)

        self.guess_button = tk.Button(
            button_frame,
            text="Tebak",
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            width=15,
            height=2,
            relief=tk.RAISED,
            bd=0,
            cursor="hand2",
            command=self.check_guess
        )
        self.guess_button.pack(pady=5)

        self.reset_button = tk.Button(
            button_frame,
            text="Reset Game",
            font=("Arial", 11),
            bg="#95a5a6",
            fg="white",
            width=15,
            height=1,
            relief=tk.RAISED,
            bd=0,
            cursor="hand2",
            command=self.reset_game
        )
        self.reset_button.pack(pady=5)

        self.guess_button.bind("<Enter>", lambda e: self.guess_button.config(bg="#2980b9"))
        self.guess_button.bind("<Leave>", lambda e: self.guess_button.config(bg="#3498db"))
        self.reset_button.bind("<Enter>", lambda e: self.reset_button.config(bg="#7f8c8d"))
        self.reset_button.bind("<Leave>", lambda e: self.reset_button.config(bg="#95a5a6"))

    def reset_game(self):
        self.secret_number = random.randint(1, 1000)
        self.min_range = 1
        self.max_range = 1000
        self.guesses = 0
        self.result_label.config(text="")
        self.attempts_label.config(text="Percobaan: 0")
        self.range_label.config(text=f"Masukkan angka antara {self.min_range} dan {self.max_range}:")
        self.input_entry.delete(0, tk.END)
        self.input_entry.focus()

    def check_guess(self):
        guess_text = self.input_entry.get().strip()

        if not guess_text:
            messagebox.showwarning("Input Kosong", "Tolong masukkan angka!")
            return

        if not guess_text.isdigit():
            messagebox.showwarning("Input Tidak Valid", "Tolong masukkan angka yang valid!")
            return

        guess = int(guess_text)

        if guess < self.min_range or guess > self.max_range:
            messagebox.showwarning(
                "Diluar Jangkauan",
                f"Tebakan harus antara {self.min_range} dan {self.max_range}"
            )
            return

        self.guesses += 1
        self.attempts_label.config(text=f"Percobaan: {self.guesses}")

        if guess == self.secret_number:
            self.result_label.config(
                text=f"Selamat! Angka yang benar adalah {self.secret_number}.",
                fg="#28fd81"
            )
            messagebox.showinfo(
                "Kamu Menang!",
                f"Kamu berhasil menebak dalam {self.guesses} kali percobaan!\n\nMau main lagi?"
            )
            self.reset_game()
        elif guess < self.secret_number:
            self.result_label.config(
                text="Coba angka yang lebih besar.",
                fg="#fa0c0c"
            )
            self.min_range = guess + 1
        else:
            self.result_label.config(
                text="Coba angka yang lebih kecil.",
                fg="#fa0c0c"
            )
            self.max_range = guess - 1

        self.range_label.config(text=f"Masukkan angka antara {self.min_range} dan {self.max_range}:")
        self.input_entry.delete(0, tk.END)
        self.input_entry.focus()


if __name__ == "__main__":
    root = tk.Tk()
    game = TebakAngkaGame(root)
    root.mainloop()