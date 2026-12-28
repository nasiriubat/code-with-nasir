# React for beginners: a packing list

The small app from the Code with Nasir video "React for beginners". Four things to pack, one button each, and a counter that updates by itself.

| File | What it is |
|---|---|
| `src/App.jsx` | The finished app |
| `src/App.css` | How it looks |
| `steps/1-component.jsx` | One component |
| `steps/2-props.jsx` | The same component with a prop |
| `steps/3-list.jsx` | A list and `map` |
| `steps/4-does-not-update.jsx` | The mistake: a normal variable, so the page never changes |
| `steps/5-state.jsx` | The same app with `useState` |

## Run it

You need [Node.js](https://nodejs.org). Then, in this folder:

```
npm install
npm run dev
```

Open the address it prints. To try another step, copy its text into `src/App.jsx` and save.

## Your turn

1. Add your own things to the list.
2. Click a packed item again to unpack it. One answer: `answers/unpack.jsx`

Made with `npm create vite@latest packing -- --template react`. Tested in Chromium with React 19 and Vite 8 on 28 December 2026.
