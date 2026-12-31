export function total(items) {
  return items.reduce((sum, i) => sum + i.cents * i.qty, 0);
}
export const euro = cents => '€' + (cents / 100).toFixed(2);
