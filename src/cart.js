// All money is counted in whole cents.
export function total(items) {
  return items.reduce((sum, i) => sum + i.cents * i.qty, 0);
}
