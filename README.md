# Next.js for beginners

The code from the Code with Nasir video "Next.js for beginners". Built by Claude.

## Run it

You need Node.js 20.9 or newer.

```
npm install
npm run dev
```

Open http://localhost:3000. Stop it with Ctrl + C.

## How we started

```
npx create-next-app@latest my-shop --js --empty --no-tailwind --no-eslint --yes
```

## Files

- `app/page.js`: the home page, `/`
- `app/about/page.js`: `/about`
- `app/shirts/[id]/page.js`: one page for every shirt, `/shirts/blue` and `/shirts/green`
- `app/shirts/[id]/like.js`: the like button, which runs in the browser because of `"use client"`
- `app/products.js`: the shirts
- `app/globals.css`: colours and sizes

`generateStaticParams` gives Next.js the list of shirts, so `npm run build` can make their pages in advance.

## Your turn

Add a page called `contact` and a red shirt. One possible answer is in `answers`.
