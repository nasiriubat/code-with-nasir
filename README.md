# Put your localhost website online for free

A small demo site for the Code with Nasir video. Built by Claude (AI) for Nasir.

- `index.html`, `style.css`, `script.js`: the whole site, there is nothing to build
- Try it on your own computer: run `python3 -m http.server 8000` in this folder and open http://localhost:8000
- To put a copy online: push it to your own public GitHub repository, open Settings, then Pages, choose "Deploy from a branch", pick your branch, and save
- `backend/`: the small Node.js server from the second half of the video. It reads the port from the host and listens on 0.0.0.0. Start it with `npm start` inside that folder

Never push passwords or API keys. Everything in a public repository can be read by anyone.
