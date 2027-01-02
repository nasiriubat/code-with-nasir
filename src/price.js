// What does the customer pay?
export function total(cart, code) {
  let sum = 0;
  for (const item of cart) {
    sum += item.price * item.qty;
  }
  if (code === 'STUDENT') {
    sum = sum - 20;
  }
  return sum;
}
