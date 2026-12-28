const button = document.querySelector("#pick")
const answer = document.querySelector("#answer")
const meals = ["Pizza", "Curry", "Noodles", "Salad"]
let last = ""

function pick() {
  const n = Math.floor(Math.random() * meals.length)
  if (meals[n] === last) return pick()
  last = meals[n]
  return last
}

button.addEventListener("click", () => {
  answer.textContent = pick()
})
