// The answer to "your turn" in the video
function total(price: number, shipping: number, discount: number) {
  return price + shipping - discount
}

const price = "20"   // from a text field
console.log("You pay", total(Number(price), 5, 3))
