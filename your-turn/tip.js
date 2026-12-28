function addTip(bill, percent) {
  if (!(percent >= 0)) throw new Error("The tip can't be below zero")
  return Math.round(bill * (100 + percent)) / 100
}

if (typeof module !== "undefined") module.exports = { addTip }
