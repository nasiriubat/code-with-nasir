#!/usr/bin/env bash
# Makes a practice folder called "my-stuff" in the current directory:
# 300 empty photo files, two text files and a log file with 100,000 lines.
# Everything in it is made up. Works with bash on Linux, macOS and WSL.
set -eu

if [ -e my-stuff ]; then
  echo "There is already something called my-stuff here. Nothing was changed."
  exit 1
fi

mkdir my-stuff
cd my-stuff

for i in $(seq 1 300); do
  : > "$(printf 'IMG_%04d.jpg' "$i")"
done

printf 'buy milk\ncall mom\nlearn the terminal\n' > notes.txt
printf 'draft\n' > old-draft.txt

awk 'BEGIN {
  split("login ok,page loaded,cart saved,search done,image sent", info, ",")
  split("payment failed: card expired,payment failed: timeout,disk almost full", err, ",")
  for (i = 0; i < 100000; i++) {
    s = int(i * 86400 / 100000)
    t = sprintf("%02d:%02d:%02d", int(s / 3600), int(s / 60) % 60, s % 60)
    if (i % 2703 == 1403) { print t " ERROR " err[(k * k + k) % 3 + 1]; k++ }
    else print t " INFO " info[(i * 7 + int(i / 11)) % 5 + 1]
  }
}' > app.log

echo "Done. Type: cd my-stuff"
