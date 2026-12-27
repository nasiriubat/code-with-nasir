import sys, zipfile
from pathlib import Path

LIMIT = 500 * 1024 * 1024      # 500 MB is enough for us
CHUNK = 1024 * 1024


def safe_unzip(path, folder):
    total = 0
    with zipfile.ZipFile(path) as z:
        for item in z.infolist():
            if item.is_dir():
                continue
            target = Path(folder) / Path(item.filename).name
            with z.open(item) as src, open(target, "wb") as dst:
                while chunk := src.read(CHUNK):
                    total += len(chunk)      # count what really comes out
                    if total > LIMIT:
                        dst.close()
                        target.unlink()
                        sys.exit("Stopped: over 500 MB")
                    dst.write(chunk)
    print(f"Done: {total:,} bytes")


safe_unzip(sys.argv[1], sys.argv[2])
