import { useState } from 'react'
import './App.css'

const things = [
  'Passport', 'Charger',
  'Socks', 'Toothbrush',
]
const total = things.length

function Item({ name, done, onPack }) {
  return (
    <button className={done ? 'done' : ''} onClick={onPack}>
      {done ? '✓ ' : ''}{name}
    </button>
  )
}

export default function App() {
  const [packed, setPacked] = useState([])

  function pack(name) {
    if (packed.includes(name)) {
      setPacked(packed.filter(other => other !== name))
    } else {
      setPacked([...packed, name])
    }
  }

  return (
    <main>
      <h1>{packed.length} of {total} packed</h1>
      {things.map(name => (
        <Item
          key={name}
          name={name}
          done={packed.includes(name)}
          onPack={() => pack(name)}
        />
      ))}
    </main>
  )
}
