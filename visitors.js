// 100 visitors open the page at the same moment
const url = process.argv[2] || 'http://localhost:3000'
const start = Date.now(), waits = []
await Promise.all([...Array(100)].map(async () => {
  const res = await fetch(url)
  await res.text()
  if (res.ok) waits.push(Date.now() - start)
}))
const s = (ms) => (ms / 1000).toFixed(2) + ' seconds'
console.log('pages:', waits.length, 'of 100')
console.log('first visitor:', s(waits[0]))
console.log('last visitor: ', s(waits.at(-1)))
