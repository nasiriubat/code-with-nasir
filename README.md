# Five Python packages that fixed one slow, crashing script

The example from the Code with Nasir video. `report_before.py` crashes most of the time, `report_after.py` does the same job and doesn't.

```
pip install -r requirements.txt
python3 make_data.py        # makes orders.csv, about 50 MB
python3 rate_server.py      # leave this running, it is slow and unreliable on purpose
```

In a second terminal:

```
python3 try20.py report_before.py
pyinstrument report_before.py
python3 try20.py report_after.py
python3 report_after.py
```

| Package | What it fixes here |
|---|---|
| [pyinstrument](https://github.com/joerick/pyinstrument) | shows where the time goes |
| [tenacity](https://github.com/jd/tenacity) | tries again when the service fails |
| [diskcache](https://github.com/grantjenks/python-diskcache) | keeps the answers for an hour |
| [Polars](https://github.com/pola-rs/polars) | reads two million rows quickly |
| [Pydantic](https://github.com/pydantic/pydantic) | checks the settings before the work starts |

To see the last one, change `5` to `"five"` in `settings.json` and run both scripts.

Orders and exchange rates are invented. The numbers in the video are from our own computer, so yours will be different. Trying again makes a crash rare, not impossible: if the service fails five times in a row, `report_after.py` still stops. diskcache stores Python objects, so keep its folder where only you can write.
