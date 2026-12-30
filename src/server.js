import { createServer } from 'node:http';
import { total } from './cart.js';

createServer((req, res) => {
  res.end(JSON.stringify({ total: total([]) }));
}).listen(3000);
