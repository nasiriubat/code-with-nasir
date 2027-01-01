import test from "node:test";
import assert from "node:assert";
import { total } from "../src/cart.js";

test("adds up the cart", () => {
  assert.equal(total([{ cents: 1450, qty: 2 }]), 2900);
});
