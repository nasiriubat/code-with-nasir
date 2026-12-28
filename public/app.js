const user = localStorage.getItem("user") || "anna"
document.querySelector("#who").textContent = user

async function show() {
  const id = location.hash.split("/")[2] || 1
  const answer = await fetch("/api/notes/" + id, {
    headers: { authorization: "token-" + user },
  })
  const note = await answer.json()
  document.querySelector("#note").textContent = note.text || note.error
}

addEventListener("hashchange", show)
show()
