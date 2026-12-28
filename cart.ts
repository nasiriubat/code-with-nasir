function total(price: number, shipping: number) {
  return price + shipping
}

const price = "20"   // from a text field
console.log("You pay", total(Number(price), 5))
