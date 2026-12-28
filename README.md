# Is your AI-built app safe? The test app

The small notes app from the Code with Nasir video "You built an app with AI. Now put it online safely". This code was built by Claude.

- `server-with-hole.js`: anybody with a login can read every note. Only for learning, never put it online.
- `server.js`: the same app with the fix. Look for `AND owner = ?`.

## Try it

You need Node.js 22.13 or newer.

```bash
npm install
node seed.js
node server-with-hole.js
```

Open http://localhost:3000/#/notes/1, then change the 1 to a 2. You are Anna, and you are reading Ben's note.

Now stop it, run `node server.js` and try the same address again. The answer is "Not found".

To switch the account, run this in the browser console and reload: `localStorage.setItem("user", "ben")`

The login is only a demo with two fixed tokens. A real app needs real accounts.
