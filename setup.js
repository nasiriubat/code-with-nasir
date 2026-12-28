// makes shop.db: 200,000 orders of 500 products
import { DatabaseSync } from 'node:sqlite'
const db = new DatabaseSync('shop.db')
db.exec('create table orders (product integer, amount integer)')
const add = db.prepare('insert into orders values (?, ?)')
db.exec('begin')
for (let i = 0; i < 200000; i++) add.run((i * 7919) % 500, 1 + (i % 9))
db.exec('commit')
