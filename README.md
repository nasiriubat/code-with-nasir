# Why you keep hitting your Claude Code limit

The small example project from the Code with Nasir video. Claude (AI) built this example for Nasir.

`server.log` has 400 lines, and only one of them is an error. That makes it easy to see what a big file does to your session.

## Try it

You need [Claude Code](https://code.claude.com/docs/en/setup) and Node.js 22 or newer for the one small test (`npm test`).

Open Claude Code in this folder and type these one after the other:

```text
/context
Read server.log and tell me why the checkout failed
/context
/clear
Run grep -n ERROR server.log and explain the line it prints
/context
```

Compare the three numbers. Yours will differ from the ones in the video, because we ran Claude Code with a small local model.

## What helps

1. Ask for a search, not for the whole file.
2. `/clear` when you start a new task. `/resume` brings the old session back.
3. `/compact` before a long break, when you are still in the middle of a job.
4. Keep `CLAUDE.md` under 200 lines. Ours here has six. Long guides belong in a skill.
5. Choose the model at the start of a session, not in the middle.
6. Send noisy jobs to a subagent.

Sources: https://code.claude.com/docs/en/costs and https://code.claude.com/docs/en/prompt-caching
