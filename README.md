# Claude Skills for beginners

The files from the Code with Nasir video. Claude built this example.

- `.claude/skills/check-page/SKILL.md` is the skill: when to use it, what to check, how to answer.
- `.claude/skills/check-page/check.py` finds the problems a computer can count. It only needs Python 3.
- `index.html` is a small page with four problems. `fixed.html` is the same page without them.

## Try it

1. Copy the `.claude` folder into your own project and start Claude Code there.
2. Ask: "Is index.html ready to go online?" or type `/check-page index.html`.

Only the script: `python3 .claude/skills/check-page/check.py index.html`

In the Claude app, zip the `check-page` folder and upload it as a skill.
