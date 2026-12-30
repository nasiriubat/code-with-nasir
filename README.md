# A fresh Claude Code setup for developers

The example project from the video on Code with Nasir. **Claude (AI) built this repository for Nasir.**

A tiny shop with a cart, set up so that Claude Code knows the project, stays away from the password file and can't call a task done while a test fails.

| File | What it does |
| --- | --- |
| `CLAUDE.md` | The commands and rules Claude reads at the start of every session |
| `.claude/settings.json` | Blocks reading `.env`, and runs the tests every time Claude wants to stop |
| `.claude/skills/release-notes/SKILL.md` | A skill. Type `/release-notes` to use it |

## Try it

1. Copy `.env.example` to `.env`. The values are only examples.
2. Run `npm test`. You need Node.js 22 or newer, and there is nothing to install.
3. Open the folder in Claude Code and type `/permissions` to see the blocked file.
4. In `src/cart.js`, change `+=` to `-=` and run `npm test` again. The test fails, so the Stop hook sends Claude back to work.

## Good to know

- The block on `.env` covers Claude's file tools and the file commands Claude Code recognises, such as `cat`. A script that opens the file itself can still read it. For a harder wall, use the sandbox: https://code.claude.com/docs/en/sandboxing
- If the Stop hook blocks eight times in a row without progress, Claude Code ends the turn anyway: https://code.claude.com/docs/en/hooks-guide
- The hook command works in Bash. On Windows, install Git for Windows so that Claude Code can use it.

Checked with Claude Code 2.1.358 on 30 December 2026.
