# A tiny Shazam

The code from the Code with Nasir video "How Does Shazam Know the Song?". It remembers songs as pairs of
loud points and finds them again from a few noisy seconds.

```
python -m venv .venv && source .venv/bin/activate      (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
python learn.py my_music/*.mp3                          (needs ffmpeg)
ffmpeg -i recording.m4a -ac 1 -ar 11025 clip.wav
python find.py clip.wav
```

- `shazam.py`: the peaks, the pairs and the search
- `learn.py`: makes `db.npz` from your own music
- `find.py`: finds a short clip
- `clip.wav`: the clip from the video, 5 seconds of Mozart (piano: Brendan Kinsella, public domain) with 14 voices on top.
  It is only found if that recording is in your `db.npz`.

In our test with 1,011 public domain recordings, 150 random clips of 5 seconds gave: 149 found without noise,
118 with voices as loud as the music, 36 with voices 9 dB louder.

The idea comes from Avery Wang's paper "An Industrial-Strength Audio Search Algorithm" (2003).
This is a small teaching version, not Shazam's own code.
Shazam's method was patented, so check the legal situation before you use this in a product.
