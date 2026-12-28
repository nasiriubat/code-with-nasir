import './App.css'

const things = [
  'Passport', 'Charger',
  'Socks', 'Toothbrush',
]
const total = things.length

function Item({ name }) {
  return <button>{name}</button>
}

export default function App() {
  return (
    <main>
      <h1>0 of {total} packed</h1>
      {things.map(name => (
        <Item key={name} name={name} />
      ))}
    </main>
  )
}
