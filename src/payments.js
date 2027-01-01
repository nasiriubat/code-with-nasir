export async function charge(card, cents, { timeout }) {
  const res = await fetch("https://pay.example/charge", {
    method: "POST",
    body: JSON.stringify({ card, cents }),
    signal: AbortSignal.timeout(timeout),
  });
  return res.json();
}
