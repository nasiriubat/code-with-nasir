import test from 'node:test'
import assert from 'node:assert'
import { discount } from './price.js'

test('20 percent off 50 is 40', () => {
  assert.equal(discount(50, 20), 40)
})
