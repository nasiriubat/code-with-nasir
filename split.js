function splitBill(bill, people) {
  if (!(bill > 0)) throw new Error("Type a bill above zero")
  if (!Number.isInteger(people) || people < 1) throw new Error("At least one person has to pay")
  const cents = Math.round(bill * 100)
  const base = Math.floor(cents / people)
  const extra = cents % people
  return Array.from({ length: people }, (_, i) => (base + (i < extra ? 1 : 0)) / 100)
}

if (typeof module !== "undefined") module.exports = { splitBill }
