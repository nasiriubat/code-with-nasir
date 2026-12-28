const button = document.querySelector("#pik")
const answer = document.querySelector("#answer")
const meals = ["Pizza", "Curry", "Noodles", "Salad"]

button.addEventListener("click", () => {
  const n = Math.floor(Math.random() * meals.length)
  answer.textContent = meals[n]
})
