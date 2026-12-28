---
description: >
  Checks a web page before it goes online.
  Use it when I ask if a page is ready,
  or before I publish.
---

Check the page for:
1. a real title, not "Untitled"
2. a description for Google
3. an alt text for every picture
4. the viewport line, so it fits on a phone

Run `python3 .claude/skills/check-page/check.py <file>`
first, then read the page yourself.

Answer like this:
- problems first, one line each, with the line number
- then "Ready" or "Not ready"
