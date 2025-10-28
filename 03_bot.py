import pyautogui
import time
import pyperclip 


# Small delay to let you switch to the right window
time.sleep(3)

# Step 1: Click on the icon
pyautogui.click(1322, 1050)
time.sleep(1)  # wait for app or window to open if needed

# Step 2: Drag to select text
pyautogui.moveTo(533, 195)
pyautogui.dragTo(918, 821, duration=1, button='left')

# Step 3: Copy selected text (Ctrl + C)
pyautogui.hotkey('ctrl', 'c')
pyautogui.click(533, 195)
time.sleep(0.5)

# Step 4: Get text from clipboard
copied_text = pyperclip.paste()

print("Copied text:")
print(copied_text)




# Step 1: Click at a specific position (example coordinates)
pyautogui.click(850, 915)  # Change coordinates as needed
time.sleep(0.5)

# Step 2: Paste text (use Ctrl+V)
text_to_paste = "Do Nothing"
pyperclip.copy(text_to_paste)
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.3)

# Step 3: Press Enter
pyautogui.press('enter')