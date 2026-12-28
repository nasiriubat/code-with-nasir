const button = document.querySelector("#pick")
const answer = document.querySelector("#answer")
const meals = ["Pizza", "Curry", "Noodles", "Salad", "Tacos"]

button.addEventListener("click", () => {
  const n = Math.floor(Math.random() * meals.length)
  answer.textContent = meals[n]
})
