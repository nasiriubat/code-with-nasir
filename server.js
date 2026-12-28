import http from 'node:http'
import { DatabaseSync } from 'node:sqlite'

const db = new DatabaseSync('shop.db')
const best = db.prepare(`
  select product, sum(amount) as sold from orders
  group by product order by sold desc limit 10`)

let saved, until = 0
function bestsellers() {
  if (process.env.CACHE && Date.now() < until) return saved
  saved = JSON.stringify(best.all())
  until = Date.now() + 10_000
  return saved
}

http.createServer((req, res) => {
  res.end(bestsellers())
}).listen(process.env.PORT || 3000)
