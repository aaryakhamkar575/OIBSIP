"""Random Password Generator - Advanced (tkinter GUI)
Install clipboard support:  pip install pyperclip
"""
import secrets
import string
import tkinter as tk
from tkinter import ttk

try:
    import pyperclip
except ImportError:  # falls back to tkinter's own clipboard
    pyperclip = None

AMBIGUOUS = set("0Ol1I|")
HISTORY_SIZE = 5
rng = secrets.SystemRandom()  # secure shuffle


def build_pools(upper, lower, digits, symbols, no_ambiguous):
    pools = []
    for enabled, chars in ((upper, string.ascii_uppercase),
                           (lower, string.ascii_lowercase),
                           (digits, string.digits),
                           (symbols, string.punctuation)):
        if enabled:
            if no_ambiguous:
                chars = "".join(c for c in chars if c not in AMBIGUOUS)
            pools.append(chars)
    return pools


def generate(length, pools):
    chars = [secrets.choice(p) for p in pools]          # >=1 of each type
    all_chars = "".join(pools)
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]
    rng.shuffle(chars)
    return "".join(chars)


def strength(password, types_used):
    score = 0
    score += 1 if len(password) >= 8 else 0
    score += 1 if len(password) >= 12 else 0
    score += 1 if len(password) >= 16 else 0
    score += types_used  # 2-4 points
    if score <= 4:
        return "Weak", 33, "#d9534f"
    if score <= 6:
        return "Medium", 66, "#f0ad4e"
    return "Strong", 100, "#5cb85c"


class App:
    def __init__(self, root):
        self.root = root
        root.title("Password Generator")
        root.geometry("430x520")
        root.resizable(False, False)
        self.history = []

        self.length = tk.IntVar(value=16)
        self.upper = tk.BooleanVar(value=True)
        self.lower = tk.BooleanVar(value=True)
        self.digits = tk.BooleanVar(value=True)
        self.symbols = tk.BooleanVar(value=True)
        self.no_amb = tk.BooleanVar(value=False)
        self.pw = tk.StringVar()

        f = ttk.Frame(root, padding=15)
        f.pack(fill="both", expand=True)

        ttk.Label(f, text="Length (8-64)").grid(row=0, column=0, sticky="w")
        ttk.Spinbox(f, from_=8, to=64, textvariable=self.length, width=5,
                    command=self.update_label).grid(row=0, column=1, sticky="e")
        self.slider = ttk.Scale(f, from_=8, to=64, orient="horizontal",
                                command=self.on_slide)
        self.slider.set(16)
        self.slider.grid(row=1, column=0, columnspan=2, sticky="ew", pady=5)

        for i, (txt, var) in enumerate([("Uppercase (A-Z)", self.upper),
                                        ("Lowercase (a-z)", self.lower),
                                        ("Numbers (0-9)", self.digits),
                                        ("Symbols (!@#$)", self.symbols),
                                        ("Exclude ambiguous (0 O l 1 I |)", self.no_amb)]):
            ttk.Checkbutton(f, text=txt, variable=var).grid(
                row=2 + i, column=0, columnspan=2, sticky="w")

        ttk.Button(f, text="Generate", command=self.on_generate).grid(
            row=7, column=0, columnspan=2, sticky="ew", pady=10)

        ttk.Entry(f, textvariable=self.pw, font=("Courier", 13),
                  state="readonly", justify="center").grid(
            row=8, column=0, columnspan=2, sticky="ew")

        self.bar = ttk.Progressbar(f, maximum=100)
        self.bar.grid(row=9, column=0, columnspan=2, sticky="ew", pady=(10, 2))
        self.strength_lbl = ttk.Label(f, text="Strength: -")
        self.strength_lbl.grid(row=10, column=0, columnspan=2)

        self.msg = ttk.Label(f, text="", foreground="#d9534f")
        self.msg.grid(row=11, column=0, columnspan=2)

        ttk.Button(f, text="Copy to Clipboard", command=self.copy).grid(
            row=12, column=0, columnspan=2, sticky="ew", pady=5)

        ttk.Label(f, text=f"Last {HISTORY_SIZE} (this session only)").grid(
            row=13, column=0, columnspan=2, sticky="w", pady=(10, 0))
        self.hist_box = tk.Listbox(f, height=HISTORY_SIZE, font=("Courier", 10))
        self.hist_box.grid(row=14, column=0, columnspan=2, sticky="ew")
        f.columnconfigure(0, weight=1)

    def on_slide(self, val):
        self.length.set(int(float(val)))

    def update_label(self):
        self.slider.set(self.length.get())

    def copy(self):
        text = self.pw.get()
        if not text:
            return
        if pyperclip:
            pyperclip.copy(text)
        else:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
        self.msg.config(text="Copied!", foreground="#5cb85c")

    def on_generate(self):
        try:
            n = int(self.length.get())
        except (tk.TclError, ValueError):
            self.msg.config(text="Length must be a number.", foreground="#d9534f")
            return
        if not 8 <= n <= 64:
            self.msg.config(text="Length must be 8-64.", foreground="#d9534f")
            return
        pools = build_pools(self.upper.get(), self.lower.get(),
                            self.digits.get(), self.symbols.get(), self.no_amb.get())
        if len(pools) < 2:
            self.msg.config(text="Select at least 2 character types.",
                            foreground="#d9534f")
            return

        password = generate(n, pools)
        self.pw.set(password)
        label, pct, color = strength(password, len(pools))
        self.bar["value"] = pct
        self.strength_lbl.config(text=f"Strength: {label}", foreground=color)

        self.history.insert(0, password)
        self.history = self.history[:HISTORY_SIZE]
        self.hist_box.delete(0, tk.END)
        for h in self.history:
            self.hist_box.insert(tk.END, h)
        self.copy()  # auto-copy on generation


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
