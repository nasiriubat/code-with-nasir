"""A tiny Shazam: remember songs as pairs of peaks, then find one from a noisy clip."""
import numpy as np
from scipy.ndimage import maximum_filter
from scipy.signal import stft

RATE = 11025


def peaks(sound):
    """The loudest points of the spectrogram, as (time, pitch)."""
    _, _, z = stft(sound, RATE, nperseg=1024, noverlap=512)
    loud = np.log(np.abs(z[:512]) + 1e-6)
    top = (loud == maximum_filter(loud, size=(25, 15))) & (loud > np.median(loud) + 1)
    pitch, time = np.nonzero(top)
    order = np.argsort(time, kind="stable")
    return time[order], pitch[order]


def fingerprints(sound, fan=8):
    """Join every peak with the next few: (pitch 1, pitch 2, gap) and the time."""
    time, pitch = peaks(sound)
    keys, starts = [], []
    for k in range(1, fan + 1):
        gap = time[k:] - time[:-k]
        ok = (gap > 0) & (gap < 128)
        keys.append((pitch[:-k] << 16 | pitch[k:] << 7 | gap)[ok])
        starts.append(time[:-k][ok])
    return np.concatenate(keys), np.concatenate(starts)


class Shazam:
    def __init__(self, keys, songs, times, names):
        order = np.argsort(keys, kind="stable")
        self.keys, self.songs, self.times = keys[order], songs[order], times[order]
        self.names = names

    def find(self, clip):
        keys, starts = fingerprints(clip)
        a = np.searchsorted(self.keys, keys, "left")
        b = np.searchsorted(self.keys, keys, "right")
        rows = np.concatenate([np.arange(i, j) for i, j in zip(a, b)] or [[]]).astype(int)
        shift = self.times[rows] - np.repeat(starts, b - a)
        # the right song has many matches with the SAME shift in time
        votes = self.songs[rows].astype(np.int64) << 20 | (shift + 4096)
        value, count = np.unique(votes, return_counts=True)
        if not len(count):
            return None, 0
        best = count.argmax()
        return self.names[value[best] >> 20], int(count[best])
