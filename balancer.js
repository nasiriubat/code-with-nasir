import http from 'node:http'

const servers = [4001, 4002, 4003]
let turn = 0

function send(req, res, n, tries = 3) {
  if (tries === 0) return res.writeHead(503).end('all servers are down')
  const port = servers[n % servers.length]
  http.get({ port, path: req.url }, (page) => page.pipe(res))
    .on('error', () => send(req, res, n + 1, tries - 1))
}

http.createServer((req, res) => send(req, res, turn++)).listen(3000)
