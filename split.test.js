const test = require("node:test")
const assert = require("node:assert")
const { splitBill } = require("./split.js")

const cents = (list) => list.reduce((sum, x) => sum + Math.round(x * 100), 0)

test("100 for 3 people adds up", () => {
  assert.equal(cents(splitBill(100, 3)), 10000)
})

test("nobody to pay is an error", () => {
  assert.throws(() => splitBill(100, 0))
})
