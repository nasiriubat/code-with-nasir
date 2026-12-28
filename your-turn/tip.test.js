const test = require("node:test")
const assert = require("node:assert")
const { addTip } = require("./tip.js")
const { splitBill } = require("../split.js")

test("10 percent on 100 is 110", () => {
  assert.equal(addTip(100, 10), 110)
})

test("a tip below zero is an error", () => {
  assert.throws(() => addTip(100, -20))
})

test("the bill with tip still adds up", () => {
  const shares = splitBill(addTip(100, 10), 3)
  assert.equal(shares.reduce((sum, x) => sum + Math.round(x * 100), 0), 11000)
})
