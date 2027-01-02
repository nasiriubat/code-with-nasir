import test from 'node:test';
import assert from 'node:assert';
import { total } from '../src/price.js';

const order = [{ name: 'Flat white', price: 5, qty: 2 }];

test('two coffees cost 10 euros', () => {
  assert.equal(total(order), 10);
});

test('students get 20 percent off', () => {
  assert.equal(total(order, 'STUDENT'), 8);
});
