// the price after a discount, in percent
export function discount(price, percent) {
  return price - price * percent / 100
}
