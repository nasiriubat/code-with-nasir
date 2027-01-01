import { total } from "./cart.js";
import { charge } from "./payments.js";

export async function checkout(order) {
  const cents = total(order.items);
  const receipt = await charge(order.card, cents, { timeout: 300 });
  return { id: order.id, cents, receipt };
}
