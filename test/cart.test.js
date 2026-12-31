import { test } from 'node:test';
import assert from 'node:assert';
import { total, euro } from '../public/cart.js';

const cart = [{ cents: 1250, qty: 2 }, { cents: 700, qty: 1 }];

test('adds up the cart', () => assert.equal(total(cart), 3200));
test('empty cart is zero', () => assert.equal(total([]), 0));
test('shows euros', () => assert.equal(euro(3200), '€32.00'));
