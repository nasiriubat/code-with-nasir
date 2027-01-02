# CLAUDE.md rules that Claude can follow

The example files and the small test from the Code with Nasir video. Claude (AI) built this example for Nasir.

## The files

- `AGENTS.md`: the team's rules. Claude Code reads this file if there is no CLAUDE.md or CLAUDE.local.md.
- `CLAUDE.local.example.md`: a private note. Copy it to `CLAUDE.local.md` (Git ignores that name). The first line, `@AGENTS.md`, keeps the team's rules loaded. Without that line, Claude Code skips AGENTS.md as soon as your own file exists.
- `.claude/rules/tests.md`: rules that only load when Claude opens a file in `test/`.

Open Claude Code in this folder, type `/context all`, and look for "Memory files" to see what is loaded. Try it with and without the first line of `CLAUDE.local.md`.

## The test: vague or exact?

`rule-test/rule_test.py` gives a small local model (Qwen 3.5, 2 billion parameters, through Ollama) the same task with a vague rule and with an exact rule, 10 times each. All answers are in `rule-test/results.json`.

| What we wanted | Vague rule worked | Exact rule worked |
| --- | --- | --- |
| Money in whole cents | 0 of 10 | 2 of 10 |
| A comment that starts with "Why:" | 0 of 10 | 7 of 10 |
| True or false names start with "is" | 4 of 10 | 4 of 10 |
| At most two sentences | 0 of 10 | 9 of 10 |
| Together | 4 of 40 | 22 of 40 |

This is a small test with a tiny model, and "worked" is checked by a simple text search. It shows the direction. It doesn't show how well Claude itself follows rules.

Source: https://code.claude.com/docs/en/memory
