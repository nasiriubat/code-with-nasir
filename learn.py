"""Teach it your own music: python learn.py my_music/*.mp3  (needs ffmpeg)"""
import subprocess, sys
from pathlib import Path
import numpy as np
from shazam import fingerprints, RATE

keys, songs, times, names = [], [], [], []
for file in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", file, "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"],
                         capture_output=True).stdout
    key, time = fingerprints(np.frombuffer(raw, np.int16) / 32768)
    keys.append(key)
    times.append(time.astype(np.int32))
    songs.append(np.full(len(key), len(names), np.int32))
    names.append(Path(file).stem)
    print(len(names), names[-1], len(key), "pairs")
np.savez("db.npz", keys=np.concatenate(keys), songs=np.concatenate(songs), times=np.concatenate(times), names=np.array(names))
