# Vibe coding for beginners

The app from the Code with Nasir video "Vibe Coding for Beginners". Claude wrote this code from a description.

It splits a restaurant bill. The first version works until you type 100 for 3 people (one cent is missing) or 0 people (everybody pays infinity dollars).

| Path | What it is |
| --- | --- |
| `first-version/index.html` | the first app, with both mistakes |
| `index.html` and `split.js` | the repaired app |
| `split.test.js` | the test with the same numbers |
| `your-turn/` | one answer to the task: a tip in percent |

## Try it

Open `index.html` in your browser. To run the tests you need Node.js 20 or newer:

```
node --test
```

## The loop

1. Describe it: what goes in, what comes out, how it looks.
2. Run it.
3. Try to break it: 100 for 3, 0 people, an empty field.
4. Say exactly what you typed, what you saw and what you expected.
5. Save the version that works with Git.

Tested with Node.js 22.24 in December 2026.
