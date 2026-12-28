# TypeScript for beginners

The code from the Code with Nasir video "TypeScript for Beginners". Claude built this example.

A small shop adds a price from a text field and 5 for shipping. In JavaScript the customer pays 205 instead of 25. TypeScript finds the mistake before the program runs.

| File | What it shows |
| --- | --- |
| `cart.js` | the bug, in JavaScript |
| `cart.ts` | the same file with types, fixed |
| `product.ts` | describing a product, with a size that can be missing |
| `cart-with-discount.ts` | the answer to "your turn" |

## Try it

You need Node.js 22.18 or newer.

```
npm install
npm run check
node cart.ts
```

No message from the check means that everything is fine.

**See the error yourself:** in `cart.ts`, change `Number(price)` back to `price` and run the check again. Then run `node cart.ts`: it still prints 205, because Node.js removes the types and doesn't check them.

Tested with Node.js 22.24 and TypeScript 7.1.2 in December 2026.
