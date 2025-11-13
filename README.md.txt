# Typing Logger (Consent-only) — Prodigy InfoTech Task 4 (Safe alternative)

## Description
A simple, consent-only typing logger that records keystrokes typed **inside the program window** and saves them to `typing_log.txt`.  
This project demonstrates handling keyboard events and saving logs while respecting privacy and consent — it does **not** capture system-wide keystrokes.

## How it works
- Open the program and click **Start Logging**.
- Type inside the text box (only these keys are recorded).
- Click **Stop Logging** to stop writing to the log file.
- The log file stores timestamped, readable entries.

## How to run (Windows PowerShell)
1. Open PowerShell in the project folder:
```
cd "F:\Prodigy_Task4_TypingLogger"
```
2. Run:
```
python main.py
```

## Files
- `main.py` — main Python GUI program (Tkinter)  
- `typing_log.txt` — log output (created during testing)  
- `screenshots/` — run proofs (01_run.png, 02_logging.png, 03_logfile.png)

## Ethical note
This app only logs keystrokes inside its own window, and should be used only with explicit consent. Building software that captures global keystrokes without informed permission is unethical and often illegal.
