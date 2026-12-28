# System design for beginners

The code from the Code with Nasir video "System design for beginners". Built by Claude.

You need Node.js 22.13 or newer. There is nothing to install.

```
node setup.js        # makes shop.db with 200,000 orders, once
```

## 1. One server

```
node server.js       # in one terminal
node visitors.js     # in a second one: 100 visitors at the same moment
```

## 2. Three servers and a load balancer

Stop the first server, then open four terminals:

```
PORT=4001 node server.js
PORT=4002 node server.js
PORT=4003 node server.js
node balancer.js
```

Run `node visitors.js` again. Then stop one of the three servers with Ctrl + C and run it once more: nobody is lost.

## 3. One server with a cache

```
CACHE=1 node server.js
```

The answer is kept for 10 seconds.

## What we measured

| | last of 100 visitors waited |
|---|---|
| one server | 3.69 seconds |
| three servers | 1.28 seconds |
| three servers, one switched off | 2.44 seconds |
| one server with a cache | 0.11 seconds |

Your numbers will differ: they depend on your computer.

On Windows, set the variables first: `$env:PORT=4001; node server.js` in PowerShell.
