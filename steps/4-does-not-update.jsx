import './App.css'

const things = [
  'Passport', 'Charger',
  'Socks', 'Toothbrush',
]
const total = things.length

function Item({ name, done, onPack }) {
  return (
    <button disabled={done} onClick={onPack}>
      {done ? '✓ ' : ''}{name}
    </button>
  )
}

export default function App() {
  let packed = []

  function pack(name) {
    packed.push(name)
    console.log(packed)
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
