import { total, euro } from './cart.js';
const items = [
  { name: 'Dark roast', cents: 1250, qty: 2 },
  { name: 'Paper filters', cents: 700, qty: 1 },
];
const $ = id => document.getElementById(id);
$('items').innerHTML = items.map(i => `<li><span>${i.qty} × ${i.name}</span><span>${euro(i.cents * i.qty)}</span></li>`).join('');
$('total').textContent = euro(total(items));
$('pay').onclick = () => { $('done').hidden = false; $('pay').disabled = true; };
$('ok').onclick = () => $('cookies').remove();
