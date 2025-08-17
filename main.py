import pyautogui
import pyperclip
import time
import re
from ai_talker import ask_ai

# === Settings ===
MY_NAME = "Dhrumil Shah"

# === Function to check if latest message is NOT by you ===
def should_respond(chat_history: str, my_name=MY_NAME) -> bool:
    pattern = r'\[\d{2}:\d{2}, \d{2}/\d{2}/\d{4}\] (.*?): .*?(?=\n\[|$)'
    matches = re.findall(pattern, chat_history, re.DOTALL)

    if not matches:
        return True  # No messages found

    last_sender = matches[-1].strip().lower()
    return last_sender != my_name.lower()

# === Setup ===
sender = input("To whom do you want to chat? ")
pyperclip.copy(sender)

# === UI Boot-up (change coordinates to match your system) ===
pyautogui.PAUSE = 0.5
pyautogui.click(1372, 1040)   # WhatsApp Web tab
pyautogui.click(257, 212)     # Search box
pyautogui.hotkey('ctrl', 'v') # Paste name

pyautogui.click(329, 434)     # Click on chat

# === Loop ===
print("⚡ Bot is live. Press Ctrl+C to stop.")

try:
    while True:
        # Select chat history area
        pyautogui.moveTo(673, 261)
        pyautogui.dragTo(673, 1050, duration=1, button='left')
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.5)
        pyautogui.click(673, 261)

        chat_history = pyperclip.paste()

        if should_respond(chat_history):
            response = ask_ai(chat_history)

            time.sleep(1)
            pyautogui.click(899, 968)  # Message input
            pyperclip.copy(response)
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(0.5)
            pyautogui.press('enter')

        time.sleep(2)  # Adjust frequency as needed

except KeyboardInterrupt:
    print("🛑 Bot stopped by user.")

