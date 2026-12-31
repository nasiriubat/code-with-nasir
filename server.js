import http from 'node:http';
import { readFile } from 'node:fs/promises';
const type = { html: 'text/html', js: 'text/javascript', css: 'text/css' };
http.createServer(async (req, res) => {
  const file = req.url === '/' ? 'index.html' : req.url.slice(1);
  try {
    if (file.includes('..')) throw 0;
    const body = await readFile(new URL('./public/' + file, import.meta.url));
    res.writeHead(200, { 'content-type': type[file.split('.').pop()] ?? 'text/plain' }).end(body);
  } catch { res.writeHead(404).end('not found'); }
}).listen(4173);
