import time
import itertools
import threading

def training_animation(stop_event):

    spinner = itertools.cycle(["|", "/", "-", "\\"])

    while not stop_event.is_set():
        print(
            f"\r======== Training model {next(spinner)} ========",
            end="",
            flush=True
        )
        time.sleep(0.15)

    print("\r======== Model trained successfully! ========")

def run_with_animation(function, *args):
    stop_event = threading.Event()

    animation = threading.Thread(
        target=training_animation,
        args=(stop_event,)
    )

    animation.start()

    try:
        result = function(*args)
    finally:
        stop_event.set()
        animation.join()

    return result

import re
def normalise_text(text):
    # Remove all non-alphanumeric characters and convert to lowercase
    return re.sub(r'[^a-zA-Z0-9]', '', text).lower()