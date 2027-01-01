# Your first Claude Code subagent

The small example project from the Code with Nasir video. Claude (AI) built this example for Nasir.

The helper is one file: [`.claude/agents/log-reader.md`](.claude/agents/log-reader.md). It reads a long log in its own window and brings back three short lines.

## Try it

You need [Claude Code](https://code.claude.com/docs/en/setup) and Node.js 22 or newer for the one small test (`npm test`).

Open Claude Code in this folder and type:

```text
@agent-log-reader find the ERROR line in server.log. Why did the shop checkout fail?
/context
```

Then type `/clear`, ask `Read server.log and tell me why the checkout failed`, and look at `/context` again. The answer is the same, but now the whole log sits in your conversation.

## Use the helper in your own project

Copy the file to `.claude/agents/` in your project, or to `~/.claude/agents/` if you want it in all your projects. Change the name, the description and the rules to fit your job.

The helper's work counts toward your usage limit too. What it saves is space in your own conversation.

Source: https://code.claude.com/docs/en/sub-agents
