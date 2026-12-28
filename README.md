# Node.js for beginners

Code from the Code with Nasir video "Node.js for beginners". This repository was built by Claude.

You need Node.js 22.12 or newer (the LTS version from https://nodejs.org). There is nothing to install with npm.

| File | What it shows |
| --- | --- |
| `hello.js` | JavaScript without a browser: `node hello.js` |
| `server.js` | A server that counts visitors in `visits.txt` |
| `slow.js` | One long calculation freezes every visitor |
| `waiting.js` | The same five seconds, but only waiting: nobody is blocked |
| `fixed.js` + `report.js` | The calculation runs in a worker, so the server stays free |
| `time.js` | One possible answer to the exercise |

## Try the freeze yourself

Start one server at a time, for example `node slow.js`. Open http://localhost:3000/report in one tab, and right after it http://localhost:3000 in another.
Stop a server with Ctrl + C.

What we measured, with the second visitor half a second after the first:

| File | `/report` | second visitor |
| --- | --- | --- |
| `slow.js` | 5.0 s | 4.5 s |
| `waiting.js` | 5.0 s | 0.003 s |
| `fixed.js` | 5.0 s | 0.002 s |

`server.js` uses `readFileSync`, which is easy to read but blocks for a moment. In a busy app, use the versions from `node:fs/promises` with `await`, or a database.
