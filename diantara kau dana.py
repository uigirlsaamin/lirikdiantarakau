import time
import sys
from threading import Thread, Lock

lock = Lock()

# ANSI escape codes
RED = "\033[91m"
RESET = "\033[0m"

def smooth_typing(text, speed=0.04):
    with lock:
        
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(speed)
        print()

def sing_lyric(lyric, delay, speed, is_red=False):
    time.sleep(delay)
    if is_red:
        lyric = f"{RED}{lyric}{RESET}"
    smooth_typing(lyric, speed)

def sing_song():
    lyrics = [
        ("Diantara kau dana ", 0.04, False),
        ("Diantara kau dana", 0.04, False),
        ("Cuma kamu tiada yang lain", 0.08, False),
        ("Ku bilang aku gak main main", 0.045, False),
        ("Apa yang kau mau kuturutin", 0.03, False),
        ("Sekarang kamu sama yang lain", 0.06, False)
    ]

    delays = [2.0, 4.0, 6.5, 10.0, 14.0, 17.0]

    threads = []
    for i, (lyric, speed, is_red) in enumerate(lyrics):
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed, is_red))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

   

if __name__ == "__main__":
    sing_song()