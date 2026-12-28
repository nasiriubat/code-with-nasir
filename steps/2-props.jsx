import './App.css'

function Item({ name }) {
  return <button>{name}</button>
}

export default function App() {
  return (
    <main>
      <h1>0 of 4 packed</h1>
      <Item name="Passport" />
      <Item name="Charger" />
    </main>
  )
}
