# Prodigy InfoTech - Task 4 (Safe Alternative)
# Typing Logger (consent-only)
# Author: Rafin

import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("typing_log.txt")

class TypingLoggerApp:
    def __init__(self, root):
        self.root = root
        root.title("Typing Logger (Consent-only) - Prodigy Task 4")

        self.info = tk.Label(root, text="Type in the box below. Only keystrokes inside this window are logged.")
        self.info.pack(padx=8, pady=(8, 4))

        btn_frame = tk.Frame(root)
        btn_frame.pack(fill="x", padx=8, pady=(0,4))

        self.start_btn = tk.Button(btn_frame, text="Start Logging", command=self.start_logging)
        self.start_btn.pack(side="left")

        self.stop_btn = tk.Button(btn_frame, text="Stop Logging", command=self.stop_logging, state="disabled")
        self.stop_btn.pack(side="left", padx=(6,0))

        self.clear_btn = tk.Button(btn_frame, text="Clear Log File", command=self.clear_log)
        self.clear_btn.pack(side="right")

        self.text = ScrolledText(root, width=70, height=15)
        self.text.pack(padx=8, pady=(0,8))
        self.text.bind("<Key>", self.on_keypress)

        # status
        self.status = tk.Label(root, text="Status: Stopped", anchor="w")
        self.status.pack(fill="x", padx=8, pady=(0,8))

        self.logging = False

    def start_logging(self):
        self.logging = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self.status.config(text="Status: Logging (only keys inside this window will be recorded)")

    def stop_logging(self):
        self.logging = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        self.status.config(text="Status: Stopped")

    def clear_log(self):
        if LOG_FILE.exists():
            LOG_FILE.unlink()
        self.status.config(text="Status: Log cleared")

    def on_keypress(self, event):
        # Always show the key locally in the text widget (normal behaviour).
        # Only write to file if logging is active.
        if not self.logging:
            return # do not write anything when not logging

        key_name = event.keysym # readable key name
        char = event.char if event.char and event.char != "\r" else ""
        timestamp = datetime.utcnow().isoformat(sep=" ", timespec="seconds") + "Z"

        # Construct a friendly log line:
        if char:
            entry = f"{timestamp} CHAR '{char}' (keysym={key_name})\n"
        else:
            entry = f"{timestamp} KEY (keysym={key_name})\n"

        # Append to log file
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(entry)

        # Optional: update status quickly with last key
        self.status.config(text=f"Status: Logging — last: {key_name}")

def main():
    root = tk.Tk()
    app = TypingLoggerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
