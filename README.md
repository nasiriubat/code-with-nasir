# Terminal for beginners: practice folder

This is the folder from the video. Run the script, and type along.

```bash
bash make-practice-folder.sh
cd my-stuff
```

It makes 300 empty photo files, two text files and a log file with 100,000 lines. Everything in it is made up.

| Command | What it does |
|---|---|
| `pwd` | shows the folder you are in |
| `ls` | shows what is inside |
| `cd my-stuff`, `cd ..` | goes into a folder, goes one back |
| `mkdir photos` | makes a folder |
| `cp notes.txt backup.txt` | copies a file |
| `mv old-draft.txt draft.txt` | gives a file a new name, or moves it |
| `cat notes.txt` | shows a text file |
| `rm draft.txt` | deletes a file, without a trash can |
| `mv *.jpg photos/` | moves every file that ends in `.jpg` |
| `grep ERROR app.log` | shows only the lines with `ERROR` |
| `grep ERROR app.log \| wc -l` | counts them |
| `grep "card expired" app.log \| wc -l` | counts one kind of error |

Useful keys: Tab finishes a name, the up arrow brings back your last command, and Ctrl+C stops a command.

To start again, go one folder back with `cd ..`, delete the practice folder with `rm -r my-stuff`, and run the script again. Read that line twice before you press Enter.
