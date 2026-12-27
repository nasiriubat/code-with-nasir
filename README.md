# Zip bomb: unzip a file safely

Code from the Code with Nasir video "What Happens When You Open a Zip Bomb?"

`safe_unzip.py` unpacks a zip file one piece at a time, counts the bytes that really come out, and stops at 500 MB. It doesn't trust the size written in the zip file, because that number can be wrong.

## Try it

```
mkdir out
python3 safe_unzip.py notes.zip out
```

Output:

```
Done: 10,000 bytes
```

If more than 500 MB come out, it prints `Stopped: over 500 MB` and deletes the file it was writing.

## Good to know

- You only need Python 3.8 or newer.
- Change `LIMIT` to the most your app should ever accept.
- All files go straight into one folder. Two files with the same name overwrite each other.
- The zip bomb from the video isn't in this repository, on purpose.
