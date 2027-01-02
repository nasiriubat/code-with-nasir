# Claude Code in VS Code: the practice project

The small example project from the Code with Nasir video. Claude (AI) built this example for Nasir.

A coffee shop wants to give students 20 percent off, but the code takes off 20 euros. So an order for 10 euros suddenly costs minus 10. The bug is there on purpose, and one test fails because of it.

## Try it

You need Node.js 22 or newer and [the Claude Code extension for VS Code](https://code.claude.com/docs/en/vs-code) (check that the publisher is Anthropic).

1. Open this folder in VS Code and run `npm test` in the terminal. One test fails.
2. Open `src/price.js` and select the line `sum = sum - 20;`.
3. Click the orange star at the top right and set the mode below the chat to **Manual**.
4. Ask: `This should take 20 percent off, not 20 euros. Fix it.`
5. Read the green line before you say yes, and then run `npm test` again.

The right answer is `sum = sum * 0.8;`. If Claude suggests `sum - 20 / 100`, say no: that takes off 20 cents.

To undo it, point at your message, click the small arrow and choose **Rewind code to here**. That only covers what Claude edited itself, so keep using Git as well.

Source: https://code.claude.com/docs/en/vs-code
