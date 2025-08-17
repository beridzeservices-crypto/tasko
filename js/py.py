import pyautogui
import pyperclip
import time

# Time to switch to the WhatsApp window (in seconds)
time.sleep(5)

# Set the starting number
start = 25000

for i in range(start, 0, -1):
    message = str(i)
    pyperclip.copy(message)           # Copy message to clipboard
    pyautogui.hotkey('ctrl', 'v')     # Paste into WhatsApp
    pyautogui.press('enter')          # Press Enter to send
    time.sleep(0.1)                   # Wait before sending the next message (be respectful!)
