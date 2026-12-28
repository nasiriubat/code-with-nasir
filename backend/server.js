const http = require("http")
const meals = ["Pizza", "Curry", "Noodles", "Salad"]

const server = http.createServer((req, res) => {
  const n = Math.floor(Math.random() * meals.length)
  res.end(meals[n] + "\n")
})

const port = process.env.PORT || 3000
server.listen(port, "0.0.0.0")
