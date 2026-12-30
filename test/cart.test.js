import test from 'node:test';
import assert from 'node:assert';
import { total } from '../src/cart.js';

test('adds up the cart', () => {
  const cart = [{ price: 1250, count: 2 }, { price: 300, count: 1 }];
  assert.equal(total(cart), 2800);
});
