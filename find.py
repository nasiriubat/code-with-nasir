"""Find a song from a short clip: python find.py clip.wav"""
import sys, time
import numpy as np
from scipy.io import wavfile
from shazam import Shazam, RATE

db = np.load("db.npz")
app = Shazam(db["keys"], db["songs"], db["times"], db["names"])
rate, clip = wavfile.read(sys.argv[1])
assert rate == RATE, f"save the clip as {RATE} Hz mono"

start = time.perf_counter()
name, agree = app.find(clip / 32768)
print(name)
print(f"{agree} pairs agree, {(time.perf_counter() - start) * 1000:.0f} ms")
