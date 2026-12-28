type Product = {
  name: string
  price: number
  size?: string
}

const cap: Product = { name: "Cap", price: 15 }

console.log(cap.price)
console.log(cap.size?.toUpperCase() ?? "one size")
