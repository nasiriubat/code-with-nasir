const express = require("express")
const { DatabaseSync } = require("node:sqlite")

const app = express()
const db = new DatabaseSync("notes.db")
db.exec("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, owner TEXT, text TEXT)")
app.use(express.json())
app.use(express.static("public"))

const users = { "token-anna": "anna", "token-ben": "ben" }

app.get("/api/notes/:id", (req, res) => {
  const user = users[req.headers.authorization]
  if (!user) return res.status(401).json({ error: "Please log in" })

  const note = db
    .prepare("SELECT * FROM notes WHERE id = ? AND owner = ?")
    .get(req.params.id, user)
  if (!note) return res.status(404).json({ error: "Not found" })
  res.json(note)
})

app.listen(process.env.PORT || 3000)
