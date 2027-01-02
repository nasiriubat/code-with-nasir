import http from 'node:http';
import { menu } from './menu.js';
import { total } from './price.js';

http.createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost');
  const cart = [{ ...menu[1], qty: 2 }];
  const pay = total(cart, url.searchParams.get('code'));
  res.end(`2 flat white: ${pay} euros`);
}).listen(3000, () => console.log('http://localhost:3000'));
