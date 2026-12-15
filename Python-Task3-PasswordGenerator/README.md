# Password Generator (Python GUI)

A simple desktop app built with Python and tkinter that generates strong, random passwords. It uses Python's `secrets` module, so the passwords are cryptographically secure.

## Features

- Password length from 8 to 64 characters (spinbox or slider)
- Choose character types: uppercase, lowercase, numbers, symbols
- Option to exclude look-alike characters (`0 O l 1 I |`)
- Guarantees at least one character from each selected type
- Strength meter (Weak / Medium / Strong) with a color bar
- Auto-copies the password to the clipboard on generation, plus a manual Copy button
- Shows your last 5 passwords (this session only, never saved to disk)

## Requirements

- Python 3.6 or newer
- tkinter (included with most Python installs)
- Optional: `pyperclip` for clipboard support. Without it, the app uses tkinter's built-in clipboard.

```bash
pip install pyperclip
```

> On some Linux systems, install tkinter separately: `sudo apt install python3-tk`

## Usage

```bash
python password_gui.py
```

1. Set the length with the spinbox or slider.
2. Tick the character types you want (at least 2).
3. Click **Generate**.
4. The password appears, is copied automatically, and its strength is shown.

## How strength is rated

The score is based on length (8+, 12+, 16+ characters) and the number of character types used:

| Rating | Meaning |
|--------|---------|
| Weak | Short or few character types |
| Medium | Decent length and variety |
| Strong | 16+ characters with multiple types |

## Security notes

- Passwords are generated locally and never sent anywhere.
- History is kept in memory only and is cleared when you close the app.
- Clear your clipboard after pasting if you're on a shared computer.

## License

MIT License. Free to use and modify.
